"""Phase 4: agents, guardrails, policy, audit log and export, with a scripted LLM and a fake risk scorer."""

from __future__ import annotations

import json

import pytest

from src.agent.audit import AuditLog, verify_chain
from src.agent.corpus import CorpusInfo, article_of, reference_label
from src.agent.export import to_markdown, to_pdf
from src.agent.facts import LabelLeakError, assert_no_label, build_facts
from src.agent.guardrails import CheckContext, check_statement, extract_matches, verify_citation
from src.agent.investigator import Investigator
from src.agent.policy import confidence, recommend
from src.agent.schemas import (
    ChargeArgument,
    DischargeArgument,
    Fact,
    InvestigationReport,
    LLMCitation,
    VerifiedCitation,
)
from src.config import AgentConfig, RecommendationConfig, RiskConfig, load_config
from src.rag.retriever import HybridRetriever
from src.risk.schemas import BehaviourStatement, GraphDescriptors, RiskReport, RiskScore, ShapContribution
from tests.conftest import FakeEncoder, OverlapReranker

# Synthetic test values (not results of the project)
PERF = {"ap_test": 0.7, "ap_before_drift": 0.9, "ap_from_drift": 0.05}
FAN_IN = "Funds from many sources are aggregated into a single wallet address."
PEELING = "A peeling chain moves funds through a long sequence of new addresses."


# --------------------------------------------------------------------------- fixtures
class ScriptedLLM:
    model = "scripted-llm"

    def __init__(self, *replies: object) -> None:
        self.replies = [r if isinstance(r, str) else json.dumps(r) for r in replies]
        self.calls: list[list[dict]] = []
        self.last_call = {"model": self.model, "usage": {}}

    def complete(self, messages, *, json_mode: bool = False):
        assert json_mode
        self.calls.append(messages)
        return self.replies.pop(0)


class FakeScorer:
    def __init__(self, report: RiskReport) -> None:
        self.report = report

    def build_report(self, tx_id: int) -> RiskReport:
        return self.report.model_copy(update={"risk": self.report.risk.model_copy(update={"tx_id": tx_id})})


def make_risk_report(
    *, pct: float = 99.5, time_step: int = 38, after_drift: bool = False, queries: bool = True
) -> RiskReport:
    risk = RiskScore(
        tx_id=1,
        score=0.9987,
        score_percentile_train=pct,
        time_step=time_step,
        period="test",
        after_drift=after_drift,
        base_value=-10.0,
        raw_score=6.65,
        top_contributions=[
            ShapContribution(feature="f52", group="local", value_z=-1.01, percentile_train=1, shap=4.5),
            ShapContribution(feature="f120", group="neighbourhood", value_z=2.3, percentile_train=99, shap=1.2),
        ],
        local_share=0.75,
        neighbourhood_share=0.25,
    )
    graph = GraphDescriptors(
        in_degree=12,
        out_degree=1,
        n_counterparties=13,
        n_high_risk_counterparties=0,
        share_high_risk_counterparties=0.0,
        max_counterparty_score=0.2,
        high_risk_threshold=0.98,
        in_degree_threshold=9,
        out_degree_threshold=5,
        many_sources=True,
        many_destinations=False,
        pass_through=False,
        chain_length=0,
    )
    behaviour = [
        BehaviourStatement(
            pattern="many_sources",
            statement_fr="La transaction regroupe des fonds provenant de 12 transactions sources distinctes.",
            query_en="funds from many sources aggregated into a single wallet address" if queries else None,
            evidence=["graph.in_degree"],
        ),
        BehaviourStatement(
            pattern="pass_through",
            statement_fr="Les fonds transitent par une chaîne d'adresses.",
            query_en="peeling chain sequence of new addresses" if queries else None,
            evidence=["graph.chain_length"],
        ),
    ]
    return RiskReport(
        risk=risk,
        graph=graph,
        behaviour=behaviour,
        retrieval_queries=[b.query_en for b in behaviour if b.query_en],
        caveats=["Les pas de temps durent environ deux semaines.", "Les 165 caractéristiques sont anonymes."],
    )


@pytest.fixture
def app_cfg():
    cfg = load_config()
    cfg.agent = AgentConfig(
        passages_per_query=1,
        max_passages=3,
        min_passages=1,
        legal_queries=["large cash deposits immediate wire transfers abroad"],
        legal_passages_per_query=1,
        red_team_queries=["mixing tumbling services obscure flow"],
        red_team_passages_per_query=1,
        min_extract_chars=20,
        max_attempts=2,
    )
    cfg.recommendation = RecommendationConfig()
    cfg.risk = RiskConfig()
    return cfg


@pytest.fixture
def retriever(vector_index, retrieval_cfg):
    return HybridRetriever(vector_index, FakeEncoder(), OverlapReranker(), retrieval_cfg)


def make_investigator(app_cfg, retriever, tmp_path, llm, report=None):
    return Investigator(
        FakeScorer(report or make_risk_report()),
        retriever,
        llm,
        app_cfg,
        CorpusInfo([]),
        AuditLog(tmp_path / "audit.jsonl"),
        PERF,
        {"lgbm_model_sha256": "abc", "embedding_model": "fake", "index_chunks": 5},
    )


def charge(chunk_id: str, extract: str, statement: str = "La transaction regroupe 12 sources.", elements=None):
    return {
        "affirmation": statement,
        "citations": [{"chunk_id": chunk_id, "extrait": extract}],
        "elements": elements or ["graph.in_degree"],
    }


GOOD_PROSECUTION = {
    "sources_suffisantes": True,
    "arguments": [
        charge(
            "d:art4:1",
            FAN_IN,
            "Les fonds de 12 transactions sources sont regroupés, ce qui correspond à l'indicateur cité.",
        ),
        charge(
            "d:art3:1",
            "moves funds through a long sequence of new addresses",
            "Le score dépasse 99,5 % des transactions d'entraînement et rejoint l'indicateur de chaîne.",
            ["risk.score_percentile_train", "shap.f52"],
        ),
    ],
    "synthese": "Deux indicateurs typologiques sont présents.",
}
GOOD_RED_TEAM = {
    "arguments": [
        {
            "argument": "Aucune contrepartie à score élevé.",
            "force": "moyenne",
            "preuves": ["graph.n_high_risk_counterparties"],
        },
        {"argument": "Les pas de temps durent deux semaines.", "force": "faible", "preuves": ["data.limit_1"]},
    ],
    "synthese": "Le regroupement peut correspondre à une plateforme d'échange.",
}


# --------------------------------------------------------------------------- end to end
def test_complete_report_is_valid_and_audited(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM(GOOD_PROSECUTION, GOOD_RED_TEAM)
    report = make_investigator(app_cfg, retriever, tmp_path, llm).investigate(42)

    assert InvestigationReport.model_validate_json(report.model_dump_json()) == report
    assert report.status == "complet" and report.tx_id == 42
    assert len(report.charges) == 2 and len(report.discharges) == 2
    assert {c.chunk_id for a in report.charges for c in a.citations} == {"d:art4:1", "d:art3:1"}
    assert all(
        f.key in ("graph.in_degree", "risk.score_percentile_train", "shap.f52")
        for a in report.charges
        for f in a.evidence
    )
    assert report.recommendation.rule == "R1" and report.recommendation.action == "declaration_de_soupcon_a_etudier"
    assert {r.reference for r in report.regulatory_basis} == {"Article 3", "Article 4"}
    assert report.drift_warning is None and report.guardrails == []
    assert report.prosecution_synthesis and report.red_team_synthesis

    records = AuditLog(tmp_path / "audit.jsonl").records()
    assert len(records) == 1 and verify_chain(tmp_path / "audit.jsonl")[0]
    rec = records[0]
    assert rec["run_id"] == report.provenance.run_id and rec["status"] == "complet"
    assert [c["agent"] for c in rec["llm_calls"]] == ["charge", "decharge"]
    assert rec["llm_calls"][0]["messages"][1]["content"]  # full prompt is kept
    assert rec["passages"] and all(len(p["text_sha256"]) == 64 for p in rec["passages"])
    assert rec["report"]["tx_id"] == 42


def test_refusal_when_agent_declares_sources_insufficient(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM({"sources_suffisantes": False, "arguments": [], "synthese": ""})
    report = make_investigator(app_cfg, retriever, tmp_path, llm).investigate(7)
    assert report.status == "refus_sources_insuffisantes"
    assert report.recommendation.action is None and report.recommendation.rule == "R0"
    assert report.confidence.level == "faible"
    assert len(llm.calls) == 1  # the Red Team is not called on a refused investigation
    assert report.charges == [] and report.discharges == []


def test_refusal_without_llm_call_when_no_behaviour_pattern(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM()
    inv = make_investigator(app_cfg, retriever, tmp_path, llm, make_risk_report(queries=False))
    report = inv.investigate(7)
    assert report.status == "refus_sources_insuffisantes" and llm.calls == []
    assert any(e.check == "sources" for e in report.guardrails)


def test_refusal_when_every_charge_fails_verification(app_cfg, retriever, tmp_path):
    bad = {
        "sources_suffisantes": True,
        "arguments": [
            charge("d:art99:1", FAN_IN),  # id does not exist
            charge("d:art4:1", "Funds are pooled by an unregulated exchange in many countries."),  # not in the text
        ],
    }
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(bad)).investigate(7)
    assert report.status == "refus_sources_insuffisantes"
    checks = [(e.check, e.outcome) for e in report.guardrails]
    assert ("citation_existe", "rejete") in checks and ("citation_extrait", "rejete") in checks
    assert report.confidence.level == "faible"


def test_procedural_passage_alone_and_exculpatory_facts_cannot_incriminate(app_cfg, retriever, tmp_path):
    out = {
        "sources_suffisantes": True,
        "arguments": [
            # legal (procedural) passage only
            charge("d:art5:1", "Large cash deposits followed by immediate wire transfers abroad"),
            # drift fact used as a charge
            charge("d:art4:1", FAN_IN, "Le modèle est en dérive.", ["risk.after_drift"]),
            charge("d:art4:1", FAN_IN, "Regroupement de 12 sources.", ["graph.in_degree"]),
        ],
    }
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(out, GOOD_RED_TEAM)).investigate(7)
    assert report.status == "complet" and len(report.charges) == 1
    details = " ".join(e.detail for e in report.guardrails)
    assert "procéduraux" in details and "risk.after_drift" in details


def test_invalid_json_is_retried_once(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM("not json at all", GOOD_PROSECUTION, GOOD_RED_TEAM)
    report = make_investigator(app_cfg, retriever, tmp_path, llm).investigate(7)
    assert report.status == "complet" and len(llm.calls) == 3
    calls = AuditLog(tmp_path / "audit.jsonl").records()[0]["llm_calls"]
    assert calls[0]["parse_error"] and calls[1]["parse_error"] is None and calls[1]["attempt"] == 2


def test_label_never_reaches_the_agents(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM(GOOD_PROSECUTION, GOOD_RED_TEAM)
    report = make_investigator(app_cfg, retriever, tmp_path, llm).investigate(7)
    code_part = " ".join(m["content"].split("PASSAGES (FATF")[0] for call in llm.calls for m in call).lower()
    for marker in ("label", "ground truth", "illicit_label", "labels.npy", "vérité terrain"):
        assert marker not in code_part
    assert_no_label(report.model_dump())
    # nothing in the agent-facing schemas can even hold a label
    schema = json.dumps([RiskReport.model_json_schema(), InvestigationReport.model_json_schema()]).lower()
    assert '"label"' not in schema and "ground_truth" not in schema
    with pytest.raises(LabelLeakError):
        assert_no_label({"risk": {"score": 0.5, "label": 1}})
    with pytest.raises(LabelLeakError):
        assert_no_label([{"ground_truth": 0}])


def test_drift_warning_lowers_confidence_and_blocks_str(app_cfg, retriever, tmp_path):
    llm = ScriptedLLM(GOOD_PROSECUTION, GOOD_RED_TEAM)
    rr = make_risk_report(pct=99.9, time_step=45, after_drift=True)
    report = make_investigator(app_cfg, retriever, tmp_path, llm, rr).investigate(7)
    assert report.drift_warning and "DÉRIVE" in report.drift_warning
    assert "0.900" in report.drift_warning and "0.050" in report.drift_warning  # from the performance file
    assert report.limitations[0] == report.drift_warning
    assert report.confidence.level == "faible"
    assert report.recommendation.action == "escalader" and "dérive" in report.recommendation.rationale
    assert "DÉRIVE" in to_markdown(report)


def test_drift_warning_also_on_refused_report(app_cfg, retriever, tmp_path):
    rr = make_risk_report(time_step=48, after_drift=True, queries=False)
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(), rr).investigate(7)
    assert report.status == "refus_sources_insuffisantes" and report.drift_warning


def test_red_team_strong_needs_a_transaction_specific_fact(app_cfg, retriever, tmp_path):
    rt = {
        "arguments": [
            {"argument": "Les pas de temps durent deux semaines.", "force": "forte", "preuves": ["data.limit_1"]}
        ]
    }
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(GOOD_PROSECUTION, rt)).investigate(7)
    assert report.discharges[0].strength == "moyenne"
    assert any(e.check == "force" and e.outcome == "corrige" for e in report.guardrails)


# --------------------------------------------------------------------------- guardrail units
def ctx_for(retriever, provided_ids=("d:art4:1",)) -> CheckContext:
    facts, numbers = build_facts(make_risk_report(), RiskConfig(), PERF)
    return CheckContext(
        facts=facts,
        fact_numbers=numbers,
        provided={i: retriever.get_chunk(i) for i in provided_ids},
        corpus=retriever.chunks,
        info=CorpusInfo([]),
    )


def test_verify_citation_cases(retriever):
    ctx = ctx_for(retriever)
    ok = verify_citation(LLMCitation(chunk_id="d:art4:1", extrait=FAN_IN), ctx, "charge")
    assert ok and ok.reference == "Article 4"
    assert verify_citation(LLMCitation(chunk_id="d‑art4:1", extrait=FAN_IN), ctx, "charge") is None  # malformed
    assert (
        verify_citation(LLMCitation(chunk_id="d:art1:1", extrait="Use of mixing or tumbling services"), ctx, "charge")
        is None
    )
    assert "n'a pas été fourni" in ctx.events[-1].detail  # exists in the corpus but was not given to the agent
    assert verify_citation(LLMCitation(chunk_id="d:art4:1", extrait="Funds"), ctx, "charge") is None  # too short
    # typographic dash and spaces in the id are normalised, then verified
    assert verify_citation(LLMCitation(chunk_id=" d:art4:1 ", extrait=FAN_IN), ctx, "charge")


def test_extract_matching_is_word_for_word():
    src = "thresholds. • Making multiple high-value transactions – • in short succession, within a 24-hour period;"
    assert extract_matches("Making multiple high-value transactions – in short succession", src, 20)
    assert extract_matches("Making multiple ... within a 24-hour period", src, 20)
    assert not extract_matches("Making multiple high-value transfers in short succession", src, 20)  # changed word
    assert not extract_matches("Effectuer plusieurs transactions de valeur élevée", src, 20)  # translation
    assert not extract_matches("within a 24-hour period ... Making multiple", src, 20)  # wrong order


def test_numbers_and_legal_references_are_checked(retriever):
    ctx = ctx_for(retriever)
    cit = [verify_citation(LLMCitation(chunk_id="d:art4:1", extrait=FAN_IN), ctx, "charge")]
    assert (
        check_statement("12 sources, score au-dessus de 99,5 % ; contribution de f52 +4,5.", cit, ctx, "charge") == []
    )
    assert check_statement("Le score vaut 0,9987, soit 99,9 % arrondi à 1.", cit, ctx, "charge") == []
    problems = check_statement("Les fonds proviennent de 37 sources.", cit, ctx, "charge")
    assert problems and "37" in problems[0]
    assert check_statement("Conformément à l'article 4, le regroupement est un indicateur.", cit, ctx, "charge") == []
    assert check_statement("L'article 18a impose une vigilance renforcée.", cit, ctx, "charge")
    assert check_statement("La recommandation 16 du GAFI s'applique.", cit, ctx, "charge")
    assert check_statement("Voir [d:art4:1] pour l'indicateur.", cit, ctx, "charge") == []  # ids are not figures


def test_reference_labels():
    assert reference_label("eu-amlr-2024-1624:art69:2") == "Article 69"
    assert reference_label("eu-amld-2015-849:anxIII:1") == "Annexe III"
    assert reference_label("eu-tfr-2023-1113:rct36:1") == "Considérant 36"
    assert reference_label("fatf-va-redflags-2020:p7:4") == "p. 7"
    assert article_of("eu-amld-2015-849:art19a:1") == "19a" and article_of("fatf-x:p7:1") is None


# --------------------------------------------------------------------------- policy
def _charges(n: int) -> list[ChargeArgument]:
    cit = VerifiedCitation(
        chunk_id="d:art4:1",
        doc_id="d",
        publisher="t",
        document="t",
        reference="Article 4",
        section="s",
        extract="x" * 20,
    )
    return [ChargeArgument(statement="s", citations=[cit], evidence=[Fact(key="k", value="v")])] * n


def _risk(pct: float, after_drift: bool = False, period: str = "test") -> RiskScore:
    return make_risk_report(pct=pct, after_drift=after_drift).risk.model_copy(update={"period": period})


def test_policy_rules():
    cfg = RecommendationConfig()
    strong = [DischargeArgument(statement="s", strength="forte", evidence=[Fact(key="k", value="v")])]
    assert recommend(_risk(99.5), _charges(2), [], False, cfg).rule == "R1"
    assert recommend(_risk(99.5, after_drift=True), _charges(3), [], False, cfg).rule == "R2"
    assert recommend(_risk(99.5), _charges(2), strong, False, cfg).rule == "R2"
    assert recommend(_risk(96.0), _charges(1), [], False, cfg).rule == "R2"
    assert recommend(_risk(10.0), _charges(2), [], False, cfg).rule == "R2"  # behaviour alone can escalate
    assert recommend(_risk(10.0), _charges(1), [], False, cfg).rule == "R3"
    assert recommend(_risk(99.9), [], [], True, cfg).action is None

    assert confidence(_risk(99.5), 3, 0, [], False).level == "eleve"
    assert confidence(_risk(99.5, period="train"), 3, 0, [], False).level == "moyen"
    assert confidence(_risk(99.5), 1, 0, [], False).level == "moyen"
    assert confidence(_risk(99.5), 3, 1, [], False).level == "moyen"
    assert confidence(_risk(99.5, after_drift=True), 3, 0, [], False, 0.05).level == "faible"


# --------------------------------------------------------------------------- audit + export
def test_audit_chain_detects_tampering(tmp_path):
    log = AuditLog(tmp_path / "a.jsonl")
    log.append({"run_id": "1", "x": 1})
    log.append({"run_id": "2", "x": 2})
    assert verify_chain(log.path) == (True, 2, "2 enregistrement(s), chaîne intègre")
    lines = log.path.read_text(encoding="utf-8").splitlines()
    lines[0] = lines[0].replace('"x": 1', '"x": 9')
    log.path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ok, _, message = verify_chain(log.path)
    assert not ok and "ligne 1" in message
    log.path.write_text(lines[1] + "\n", encoding="utf-8")  # first record deleted
    assert not verify_chain(log.path)[0]


def test_export_markdown_and_pdf(app_cfg, retriever, tmp_path):
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(GOOD_PROSECUTION, GOOD_RED_TEAM)).investigate(
        7
    )
    md = to_markdown(report)
    for heading in (
        "Synthèse",
        "Arguments à charge",
        "Arguments à décharge",
        "Base réglementaire",
        "Limites",
        "Traçabilité",
    ):
        assert heading in md
    assert "Article 4" in md and FAN_IN in md and report.provenance.run_id in md
    pdf = to_pdf(report, tmp_path / "r.pdf")
    assert pdf.read_bytes()[:4] == b"%PDF" and pdf.stat().st_size > 2000


def test_drift_cannot_mitigate_outside_the_drift_period(app_cfg, retriever, tmp_path):
    rt = {
        "arguments": [
            {
                "argument": "Avant la dérive, le modèle est fiable.",
                "force": "forte",
                "preuves": ["risk.after_drift", "risk.time_step"],
            },
            {
                "argument": "Aucune contrepartie à score élevé.",
                "force": "moyenne",
                "preuves": ["graph.n_high_risk_counterparties"],
            },
        ]
    }
    report = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(GOOD_PROSECUTION, rt)).investigate(7)
    assert [d.strength for d in report.discharges] == ["moyenne"]
    assert any("hors période de dérive" in e.detail for e in report.guardrails)
