"""Orchestrates one investigation: risk report -> passages -> agents -> guardrails -> policy -> report + audit."""

from __future__ import annotations

import logging
import re
import uuid
from datetime import UTC, datetime
from typing import Any, Protocol, TypeVar

from pydantic import BaseModel, ValidationError

from src.agent.audit import AuditLog, sha256_text
from src.agent.corpus import CorpusInfo
from src.agent.facts import assert_no_label, build_facts, model_performance
from src.agent.guardrails import (
    CheckContext,
    check_statement,
    fatf_recommendations_in,
    verify_citation,
    verify_evidence,
)
from src.agent.policy import confidence, recommend
from src.agent.prompts import prosecution_messages, red_team_messages
from src.agent.schemas import (
    ChargeArgument,
    DischargeArgument,
    InvestigationReport,
    ProsecutionOutput,
    Provenance,
    RedTeamOutput,
    RegulatoryReference,
    VerifiedCitation,
)
from src.config import AppConfig
from src.llm import ChatClient
from src.provenance import git_commit
from src.rag.retriever import HybridRetriever
from src.rag.schemas import Chunk
from src.risk.schemas import RiskReport

logger = logging.getLogger(__name__)
T = TypeVar("T", bound=BaseModel)
_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.MULTILINE)
# Facts about the model's limits or the data: they can mitigate, never incriminate
EXCULPATORY_PREFIXES = ("risk.after_drift", "model.", "data.", "config.")
_PUBLISHER_ORDER = {"EUR-Lex": 0, "FATF": 1}


class RiskSource(Protocol):
    def build_report(self, tx_id: int) -> RiskReport: ...


class Investigator:
    def __init__(
        self,
        scorer: RiskSource,
        retriever: HybridRetriever,
        llm: ChatClient,
        cfg: AppConfig,
        info: CorpusInfo,
        audit: AuditLog,
        performance: dict[str, float] | None = None,
        versions: dict[str, Any] | None = None,
    ) -> None:
        self.scorer = scorer
        self.retriever = retriever
        self.llm = llm
        self.cfg = cfg
        self.info = info
        self.audit = audit
        self.performance = performance
        self.versions = versions or {}
        self._procedural: set[str] = set()

    @classmethod
    def from_config(cls, cfg: AppConfig, llm: ChatClient | None = None) -> Investigator:
        from src.config import get_settings
        from src.llm import GroqChat
        from src.rag.sources import load_sources
        from src.risk.scorer import RiskScorer

        scorer = RiskScorer.from_config(cfg)
        retriever = HybridRetriever.from_config(cfg)
        meta = retriever.vector_index.meta
        versions = {
            "lgbm_model_sha256": scorer.store.meta.get("model_sha256"),
            "elliptic_cache_created_at": scorer.store.meta.get("created_at"),
            "embedding_model": meta.get("embedding_model"),
            "index_chunks": meta.get("n_chunks"),
        }
        return cls(
            scorer,
            retriever,
            llm or GroqChat(get_settings(), cfg.llm),
            cfg,
            CorpusInfo(load_sources(cfg.paths.sources_file)),
            AuditLog(cfg.paths.audit_log),
            model_performance(),
            versions,
        )

    # ------------------------------------------------------------------ retrieval
    def _gather(
        self, queries: list[str], per_query: int, limit: int, seen: dict[str, Chunk], log: list[dict]
    ) -> list[Chunk]:
        added: list[Chunk] = []
        for q in queries:
            results = self.retriever.search(q, top_k=per_query)
            log.append({"query": q, "results": [{"chunk_id": p.chunk_id, "score": round(p.score, 6)} for p in results]})
            for p in results:
                if len(added) >= limit:
                    break
                if p.chunk_id not in seen:
                    chunk = self.retriever.get_chunk(p.chunk_id)
                    if chunk is not None:
                        seen[p.chunk_id] = chunk
                        added.append(chunk)
        return added

    # ------------------------------------------------------------------ LLM
    def _call(self, agent: str, messages: list[dict], model: type[T], calls: list[dict]) -> T | None:
        for attempt in range(1, self.cfg.agent.max_attempts + 1):
            entry: dict[str, Any] = {"agent": agent, "attempt": attempt, "messages": messages}
            try:
                raw = self.llm.complete(messages, json_mode=True)
            except Exception as exc:  # Groq returns 400 json_validate_failed when the model emits invalid JSON
                if "json_validate_failed" not in str(exc):
                    raise
                raw, entry["api_error"] = "", str(exc)[:500]
            entry.update(raw_output=raw, meta=dict(getattr(self.llm, "last_call", {}) or {}))
            try:
                parsed = model.model_validate_json(_FENCE.sub("", raw.strip()))
                entry["parse_error"] = None
                calls.append(entry)
                return parsed
            except ValidationError as exc:
                entry["parse_error"] = str(exc)[:2000]
                calls.append(entry)
                messages = [
                    *messages,
                    {"role": "assistant", "content": raw or "(vide)"},
                    {
                        "role": "user",
                        "content": "Ta réponse n'est pas un objet JSON valide pour le format demandé "
                        f"({exc.error_count()} erreur(s)). Renvoie uniquement l'objet JSON corrigé.",
                    },
                ]
        return None

    # ------------------------------------------------------------------ guardrails
    def _check_charges(self, out: ProsecutionOutput, ctx: CheckContext) -> tuple[list[ChargeArgument], int]:
        charges, rejected = [], 0
        for i, arg in enumerate(out.arguments[: self.cfg.agent.max_charges], start=1):
            cits = _dedupe([c for raw in arg.citations if (c := verify_citation(raw, ctx, "charge"))])
            evidence = verify_evidence(arg.elements, ctx, "charge")
            for fact in [f for f in evidence if f.key.startswith(EXCULPATORY_PREFIXES)]:
                ctx.event(
                    "charge", "element_charge", "rejete", f"{fact.key} décrit une limite du modèle, pas un indice"
                )
            evidence = [f for f in evidence if not f.key.startswith(EXCULPATORY_PREFIXES)]
            problems = [] if cits else ["aucune citation vérifiée"]
            if not evidence:
                problems.append("aucun élément factuel à charge valide")
            if cits and all(c.chunk_id in self._procedural for c in cits):
                problems.append("uniquement des passages procéduraux (obligation de déclaration), aucun indicateur")
            if cits:
                problems += check_statement(arg.affirmation, cits, ctx, "charge")
            if problems:
                rejected += 1
                ctx.event(
                    "charge",
                    "argument",
                    "rejete",
                    f"argument {i} : {' ; '.join(problems)} — « {arg.affirmation[:160]} »",
                )
                continue
            charges.append(ChargeArgument(statement=arg.affirmation.strip(), citations=cits, evidence=evidence))
        if len(out.arguments) > self.cfg.agent.max_charges:
            ctx.event(
                "charge",
                "nombre",
                "info",
                f"{len(out.arguments) - self.cfg.agent.max_charges} argument(s) au-delà du maximum ignoré(s)",
            )
        return charges, rejected

    def _check_discharges(self, out: RedTeamOutput, ctx: CheckContext) -> tuple[list[DischargeArgument], int]:
        kept, rejected = [], 0
        for i, arg in enumerate(out.arguments[: self.cfg.agent.max_discharges], start=1):
            cits = _dedupe([c for raw in arg.citations if (c := verify_citation(raw, ctx, "decharge"))])
            evidence = verify_evidence(arg.preuves, ctx, "decharge")
            problems = [] if evidence else ["aucune preuve factuelle valide"]
            if ctx.facts.get("risk.after_drift") == "non" and any(f.key == "risk.after_drift" for f in evidence):
                # outside the drift period, "no drift" means the score is reliable: it cannot mitigate
                problems.append("argument de dérive alors que la transaction est hors période de dérive")
            problems += check_statement(arg.argument, cits, ctx, "decharge")
            if problems:
                rejected += 1
                ctx.event(
                    "decharge",
                    "argument",
                    "rejete",
                    f"argument {i} : {' ; '.join(problems)} — « {arg.argument[:160]} »",
                )
                continue
            strength = arg.force
            specific = [f for f in evidence if f.key.split(".")[0] in {"risk", "graph", "model"}]
            if strength == "forte" and not specific:
                strength = "moyenne"
                ctx.event(
                    "decharge",
                    "force",
                    "corrige",
                    f"argument {i} : « forte » sans fait propre à la transaction -> « moyenne »",
                )
            kept.append(
                DischargeArgument(statement=arg.argument.strip(), strength=strength, evidence=evidence, citations=cits)
            )
        return kept, rejected

    def _checked_synthesis(self, text: str, cits: list[VerifiedCitation], ctx: CheckContext, agent: str) -> str | None:
        text = (text or "").strip()
        if not text:
            return None
        problems = check_statement(text, cits, ctx, agent)
        if problems:
            ctx.event(agent, "synthese", "rejete", " ; ".join(problems))
            return None
        return text

    # ------------------------------------------------------------------ main
    def investigate(self, tx_id: int) -> InvestigationReport:
        run_id = str(uuid.uuid4())
        started = datetime.now(UTC).isoformat(timespec="seconds")
        retrieval_log: list[dict] = []
        calls: list[dict] = []
        record: dict[str, Any] = {"run_id": run_id, "timestamp": started, "tx_id": int(tx_id)}
        try:
            report = self._investigate(int(tx_id), run_id, started, retrieval_log, calls, record)
        except Exception as exc:
            self.audit.append(
                {
                    **record,
                    "status": "erreur",
                    "error": repr(exc)[:2000],
                    "retrieval": retrieval_log,
                    "llm_calls": calls,
                }
            )
            raise
        return report

    def _investigate(
        self, tx_id: int, run_id: str, started: str, retrieval_log: list[dict], calls: list[dict], record: dict
    ) -> InvestigationReport:
        acfg, rcfg = self.cfg.agent, self.cfg.risk
        risk_report = self.scorer.build_report(tx_id)
        facts, numbers = build_facts(risk_report, rcfg, self.performance)
        assert_no_label(risk_report.model_dump())
        assert_no_label(facts)
        record["inputs"] = {"risk_report": risk_report.model_dump(), "facts": facts}

        seen: dict[str, Chunk] = {}
        legal_budget = len(acfg.legal_queries) * acfg.legal_passages_per_query
        typology = self._gather(
            risk_report.retrieval_queries,
            acfg.passages_per_query,
            max(acfg.max_passages - legal_budget, 0),
            seen,
            retrieval_log,
        )
        legal = self._gather(acfg.legal_queries, acfg.legal_passages_per_query, legal_budget, seen, retrieval_log)
        self._procedural = {c.chunk_id for c in legal}
        passages = typology + legal
        ctx = CheckContext(
            facts=facts,
            fact_numbers=numbers,
            provided=dict(seen),
            corpus=self.retriever.chunks,
            info=self.info,
            min_extract_chars=acfg.min_extract_chars,
        )

        charges: list[ChargeArgument] = []
        discharges: list[DischargeArgument] = []
        rejected = 0
        pros_synth = rt_synth = None
        refused = False
        if len(typology) < acfg.min_passages:
            refused = True
            why = (
                "aucun motif comportemental à rapprocher d'une typologie"
                if not risk_report.retrieval_queries
                else f"{len(typology)} passage(s) typologique(s), minimum {acfg.min_passages}"
            )
            ctx.event(
                "systeme",
                "sources",
                "info",
                f"{why} : pas d'appel au LLM",
            )
        else:
            messages = prosecution_messages(tx_id, facts, typology, legal, acfg.max_charges)
            _assert_prompt_clean(messages)
            out = self._call("charge", messages, ProsecutionOutput, calls)
            if out is None:
                refused = True
                ctx.event(
                    "charge", "format", "rejete", f"sortie non conforme au schéma après {acfg.max_attempts} essai(s)"
                )
            else:
                charges, rejected = self._check_charges(out, ctx)
                if not out.sources_suffisantes:
                    ctx.event("charge", "sources", "info", "l'agent déclare les sources insuffisantes")
                refused = (not out.sources_suffisantes) or len(charges) < acfg.min_valid_charges
                if refused and out.sources_suffisantes:
                    ctx.event(
                        "systeme",
                        "sources",
                        "info",
                        f"{len(charges)} argument(s) à charge vérifié(s), minimum {acfg.min_valid_charges}",
                    )
                if not refused:
                    pros_synth = self._checked_synthesis(out.synthese, _all_citations(charges), ctx, "charge")

        if not refused:
            rt_passages = passages + self._gather(
                acfg.red_team_queries,
                acfg.red_team_passages_per_query,
                len(acfg.red_team_queries) * acfg.red_team_passages_per_query,
                seen,
                retrieval_log,
            )
            ctx.provided = dict(seen)
            messages = red_team_messages(tx_id, facts, rt_passages, [c.statement for c in charges], acfg.max_discharges)
            _assert_prompt_clean(messages)
            rt = self._call("decharge", messages, RedTeamOutput, calls)
            if rt is None:
                ctx.event(
                    "decharge", "format", "rejete", f"sortie non conforme au schéma après {acfg.max_attempts} essai(s)"
                )
            else:
                discharges, rt_rejected = self._check_discharges(rt, ctx)
                rejected += rt_rejected
                rt_synth = self._checked_synthesis(rt.synthese, _all_citations(discharges), ctx, "decharge")

        risk = risk_report.risk
        drift_warning = self._drift_warning(risk.time_step) if risk.after_drift else None
        rec = recommend(risk, charges, discharges, refused, self.cfg.recommendation)
        conf = confidence(
            risk,
            len(_all_citations(charges)),
            rejected,
            discharges,
            refused,
            self.performance["ap_from_drift"] if self.performance else None,
        )
        limitations = ([drift_warning] if drift_warning else []) + list(risk_report.caveats)
        limitations.append(
            "Les arguments sont rédigés par un modèle de langage puis contrôlés automatiquement "
            "(existence des citations, "
            "extraits mot pour mot, chiffres et articles) ; une relecture humaine reste nécessaire."
        )
        report = InvestigationReport(
            tx_id=tx_id,
            status="refus_sources_insuffisantes" if refused else "complet",
            summary=_summary(risk_report, charges, discharges, rec.intitule, refused, drift_warning is not None),
            risk=risk,
            graph=risk_report.graph,
            behaviour=risk_report.behaviour,
            charges=charges,
            discharges=discharges,
            prosecution_synthesis=pros_synth,
            red_team_synthesis=rt_synth,
            regulatory_basis=_regulatory_basis(charges, discharges),
            confidence=conf,
            recommendation=rec,
            drift_warning=drift_warning,
            limitations=limitations,
            guardrails=ctx.events,
            provenance=Provenance(
                run_id=run_id,
                generated_at=started,
                git_commit=git_commit(),
                llm_model=getattr(self.llm, "model", None),
                lgbm_model_sha256=self.versions.get("lgbm_model_sha256"),
                elliptic_cache_created_at=self.versions.get("elliptic_cache_created_at"),
                embedding_model=self.versions.get("embedding_model"),
                index_chunks=self.versions.get("index_chunks"),
                retrieval_mode=self.cfg.retrieval.default_mode,
                audit_log=str(self.audit.path),
            ),
        )
        dumped = report.model_dump()
        assert_no_label(dumped)
        report_json = report.model_dump_json()
        self.audit.append(
            {
                **record,
                "status": report.status,
                "versions": dumped["provenance"],
                "config": {
                    "agent": acfg.model_dump(),
                    "recommendation": self.cfg.recommendation.model_dump(),
                    "retrieval": self.cfg.retrieval.model_dump(),
                    "llm": self.cfg.llm.model_dump(),
                },
                "retrieval": retrieval_log,
                "passages": [{"chunk_id": c.chunk_id, "text_sha256": sha256_text(c.text)} for c in seen.values()],
                "llm_calls": calls,
                "guardrail_events": [e.model_dump() for e in ctx.events],
                "report": dumped,
                "report_sha256": sha256_text(report_json),
            }
        )
        logger.info("investigation %s tx=%s status=%s action=%s", run_id, tx_id, report.status, rec.action)
        return report

    def _drift_warning(self, time_step: int) -> str:
        perf = ""
        if self.performance:
            perf = (
                f" Sur la période de test, l'average precision du modèle passe de "
                f"{self.performance['ap_before_drift']:.3f} "
                f"avant ce pas de temps à {self.performance['ap_from_drift']:.3f} à partir de celui-ci "
                "(eval/results/risk_model.json)."
            )
        return (
            f"AVERTISSEMENT DE DÉRIVE : pas de temps {time_step}, à partir du pas {self.cfg.risk.drift_time_step} "
            f"(fermeture d'un marché illicite majeur).{perf} Le score de risque n'est pas fiable sur cette période et "
            "ne doit pas fonder seul une décision."
        )


# ---------------------------------------------------------------------- helpers
def _assert_prompt_clean(messages: list[dict]) -> None:
    """Defence in depth: no ground-truth vocabulary may appear in what the code sends to the LLM.

    Only the code-built part is scanned (instructions + facts); the corpus passages that follow
    ``PASSAGES`` are public regulatory text and cannot carry Elliptic labels.
    """
    text = " ".join(m["content"].split("PASSAGES (FATF")[0] for m in messages).lower()
    for marker in ("labels.npy", "ground truth", "ground_truth", "vrai label", '"label"', "label:"):
        if marker in text:
            from src.agent.facts import LabelLeakError

            raise LabelLeakError(f"prompt contains {marker!r}")


def _dedupe(cits: list[VerifiedCitation]) -> list[VerifiedCitation]:
    out: dict[str, VerifiedCitation] = {}
    for c in cits:
        out.setdefault(c.chunk_id, c)
    return list(out.values())


def _all_citations(args: list[ChargeArgument] | list[DischargeArgument]) -> list[VerifiedCitation]:
    return _dedupe([c for a in args for c in a.citations])


def _natural(ref: str) -> tuple:
    return tuple(int(t) if t.isdigit() else t for t in re.split(r"(\d+)", ref))


def _regulatory_basis(charges: list[ChargeArgument], discharges: list[DischargeArgument]) -> list[RegulatoryReference]:
    groups: dict[tuple[str, str], dict[str, Any]] = {}
    for side, args in (("charge", charges), ("decharge", discharges)):
        for a in args:
            for c in a.citations:
                g = groups.setdefault(
                    (c.doc_id, c.reference),
                    {"cit": c, "chunk_ids": [], "cited_by": [], "extracts": []},
                )
                if c.chunk_id not in g["chunk_ids"]:
                    g["chunk_ids"].append(c.chunk_id)
                if side not in g["cited_by"]:
                    g["cited_by"].append(side)
                g["extracts"].append(c.extract)
    refs = [
        RegulatoryReference(
            publisher=g["cit"].publisher,
            document=g["cit"].document,
            reference=g["cit"].reference,
            section=g["cit"].section,
            url=g["cit"].url,
            chunk_ids=g["chunk_ids"],
            fatf_recommendations=fatf_recommendations_in(" ".join(g["extracts"])),
            cited_by=g["cited_by"],
        )
        for g in groups.values()
    ]
    return sorted(refs, key=lambda r: (_PUBLISHER_ORDER.get(r.publisher, 9), r.document, _natural(r.reference)))


def _summary(rr: RiskReport, charges: list, discharges: list, action_label: str, refused: bool, drift: bool) -> str:
    r = rr.risk
    period = {"train": "entraînement", "validation": "validation", "test": "test"}[r.period]
    patterns = [b.pattern for b in rr.behaviour if b.query_en]
    head = (
        f"Transaction {r.tx_id} (pas de temps {r.time_step}, période {period} du modèle) : score de risque "
        f"{r.score:.3f}, supérieur à {r.score_percentile_train:.1f} % des transactions de la période d'entraînement. "
    )
    head += f"Motifs de graphe observés : {', '.join(patterns)}. " if patterns else "Aucun motif de graphe notable. "
    if refused:
        body = (
            "Les sources réglementaires récupérées ne permettent pas d'étayer une note citée : "
            "enquête refusée, revue manuelle requise."
        )
    else:
        n_cit = len(_all_citations(charges))
        body = (
            f"{len(charges)} argument(s) à charge étayé(s) par {n_cit} citation(s) vérifiée(s) ; "
            f"{len(discharges)} argument(s) à décharge. Suggestion de priorisation : {action_label}."
        )
    tail = " Attention : période de dérive du modèle, score peu fiable." if drift else ""
    return head + body + tail
