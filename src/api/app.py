"""FastAPI application.

    uvicorn src.api.app:app --port 8000        # docs: http://localhost:8000/docs

Endpoints
* GET  /health                                 readiness (index, Elliptic cache, LLM key)
* GET  /transactions/examples                  demo transactions (no ground truth)
* GET  /transactions/{tx_id}/risk              code-only risk report (score, SHAP, behaviour) - no LLM
* POST /investigations                         full investigation (two LLM calls), logged to the audit trail
* GET  /investigations                         latest investigations from the audit log
* GET  /investigations/{run_id}                one report; /report.md and /report.pdf export it
* GET  /audit/verify                           integrity of the hash-chained audit log
* GET  /regwatch/dashboard                     regulatory-watch dashboard data
* GET  /regwatch/requirements                  filtered requirements (rule-extracted, not validated)
* GET  /evaluation                             evaluation results written by the eval scripts
* GET  /demo/ground-truth/{tx_id}              Elliptic label, for the UI "reveal" button only (can be disabled)

Heavy objects (models, index, Elliptic cache) are created on first use and shared.
"""

from __future__ import annotations

import json
import logging
import tempfile
import threading
from contextlib import asynccontextmanager
from functools import cached_property
from pathlib import Path
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse, Response
from pydantic import BaseModel

from src.agent.audit import AuditLog, verify_chain
from src.agent.export import to_markdown, to_pdf
from src.agent.schemas import InvestigationReport
from src.config import PROJECT_ROOT, AppConfig, get_config, get_settings
from src.logging_setup import setup_logging
from src.risk.schemas import RiskReport

logger = logging.getLogger(__name__)
EVAL_RESULTS = PROJECT_ROOT / "eval" / "results"
EXAMPLES = [  # curated in phases 3-4 (see docs); stratified evaluation set is appended at runtime
    {"tx_id": 70328739, "note": "transit + contreparties à risque, avant la dérive"},
    {"tx_id": 2984918, "note": "fonds éclatés vers 472 destinations"},
    {"tx_id": 230425980, "note": "chaîne de transit, période d'entraînement"},
    {"tx_id": 22703664, "note": "score maximal après la dérive, sans motif (refus attendu)"},
]


class Services:
    """Lazily built dependencies; tests replace attributes with fakes."""

    def __init__(self, cfg: AppConfig) -> None:
        self.cfg = cfg
        self._lock = threading.Lock()

    @cached_property
    def scorer(self):
        from src.risk.scorer import RiskScorer

        return RiskScorer.from_config(self.cfg)

    @cached_property
    def investigator(self):
        from src.agent.investigator import Investigator

        return Investigator.from_config(self.cfg)

    @property
    def audit(self) -> AuditLog:
        return AuditLog(self.cfg.paths.audit_log)

    def ground_truth(self, tx_id: int) -> str:
        import numpy as np

        from src.risk.store import LABELS_FILE

        pos = self.scorer.store.position(tx_id)
        label = int(np.load(self.cfg.paths.elliptic_cache_dir / LABELS_FILE, mmap_mode="r")[pos])
        return {1: "illicite", 0: "licite"}.get(label, "non étiquetée")


_services: Services | None = None


def get_services() -> Services:
    global _services
    if _services is None:
        _services = Services(get_config())
    return _services


Svc = Annotated[Services, Depends(get_services)]


@asynccontextmanager
async def lifespan(_: FastAPI):
    setup_logging(get_config().logging.level)
    yield


app = FastAPI(
    lifespan=lifespan,
    title="AML Investigation Copilot API",
    version="1.0",
    description="Aide à l'enquête LCB-FT : score de risque expliqué, note citée (GAFI / UE), Red Team, "
    "journal d'audit. L'outil assiste l'analyste et ne décide jamais.",
)


class InvestigationRequest(BaseModel):
    tx_id: int


class InvestigationSummary(BaseModel):
    run_id: str
    tx_id: int
    timestamp: str
    status: str
    action: str | None
    rule: str | None
    confidence: str | None
    drift: bool


@app.get("/health")
def health(svc: Svc) -> dict:
    p = svc.cfg.paths
    return {
        "status": "ok",
        "index": (p.index_dir / "meta.json").exists(),
        "elliptic_cache": (p.elliptic_cache_dir / "meta.json").exists(),
        "llm_configured": bool(get_settings().groq_api_key and get_settings().groq_model),
        "regwatch": (p.regwatch_dir / "dashboard.json").exists(),
    }


@app.get("/transactions/examples")
def examples() -> list[dict]:
    out = list(EXAMPLES)
    set_file = PROJECT_ROOT / "eval" / "agent_set.json"
    if set_file.exists():
        for item in json.loads(set_file.read_text(encoding="utf-8"))["items"]:
            patterns = ", ".join(item["patterns"]) or "aucun motif"
            # the ground-truth label of the evaluation set is deliberately not exposed
            out.append({"tx_id": item["tx_id"], "note": f"jeu d'évaluation, t={item['time_step']}, {patterns}"})
    return out


@app.get("/transactions/{tx_id}/risk", response_model=RiskReport)
def risk(tx_id: int, svc: Svc) -> RiskReport:
    try:
        return svc.scorer.build_report(tx_id)
    except KeyError as exc:
        raise HTTPException(404, f"transaction {tx_id} inconnue dans Elliptic") from exc


@app.post("/investigations", response_model=InvestigationReport)
def investigate(req: InvestigationRequest, svc: Svc) -> InvestigationReport:
    try:
        with svc._lock:  # one investigation at a time: the LLM quota is per minute
            return svc.investigator.investigate(req.tx_id)
    except KeyError as exc:
        raise HTTPException(404, f"transaction {req.tx_id} inconnue dans Elliptic") from exc
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc
    except Exception as exc:  # LLM / network errors: the failure is already in the audit log
        logger.exception("investigation failed")
        raise HTTPException(502, f"échec de l'enquête : {type(exc).__name__}") from exc


@app.get("/investigations", response_model=list[InvestigationSummary])
def investigations(svc: Svc, limit: int = Query(50, ge=1, le=500)) -> list[InvestigationSummary]:
    out = []
    for rec in reversed(svc.audit.records()):
        rep = rec.get("report") or {}
        reco = rep.get("recommendation") or {}
        out.append(
            InvestigationSummary(
                run_id=rec["run_id"],
                tx_id=rec["tx_id"],
                timestamp=rec["timestamp"],
                status=rec.get("status", "?"),
                action=reco.get("action"),
                rule=reco.get("rule"),
                confidence=(rep.get("confidence") or {}).get("level"),
                drift=rep.get("drift_warning") is not None,
            )
        )
        if len(out) == limit:
            break
    return out


def _report(svc: Services, run_id: str) -> InvestigationReport:
    for rec in svc.audit.records():
        if rec["run_id"] == run_id and rec.get("report"):
            return InvestigationReport.model_validate(rec["report"])
    raise HTTPException(404, f"analyse {run_id} introuvable (ou terminée en erreur)")


@app.get("/investigations/{run_id}", response_model=InvestigationReport)
def investigation(run_id: str, svc: Svc) -> InvestigationReport:
    return _report(svc, run_id)


@app.get("/investigations/{run_id}/report.md", response_class=PlainTextResponse)
def report_md(run_id: str, svc: Svc) -> PlainTextResponse:
    return PlainTextResponse(to_markdown(_report(svc, run_id)), media_type="text/markdown; charset=utf-8")


@app.get("/investigations/{run_id}/report.pdf")
def report_pdf(run_id: str, svc: Svc) -> Response:
    report = _report(svc, run_id)
    with tempfile.TemporaryDirectory() as tmp:
        data = to_pdf(report, Path(tmp) / "r.pdf").read_bytes()
    headers = {"Content-Disposition": f'attachment; filename="enquete_{report.tx_id}_{run_id[:8]}.pdf"'}
    return Response(data, media_type="application/pdf", headers=headers)


@app.get("/audit/verify")
def audit_verify(svc: Svc) -> dict:
    ok, n, message = verify_chain(svc.cfg.paths.audit_log)
    return {"ok": ok, "records": n, "message": message}


def _regwatch_file(svc: Services, name: str) -> Path:
    path = svc.cfg.paths.regwatch_dir / name
    if not path.exists():
        raise HTTPException(404, "données de veille absentes : lancer `python -m scripts.regwatch`")
    return path


@app.get("/regwatch/dashboard")
def regwatch_dashboard(svc: Svc) -> dict:
    return json.loads(_regwatch_file(svc, "dashboard.json").read_text(encoding="utf-8"))


@app.get("/regwatch/requirements")
def regwatch_requirements(
    svc: Svc,
    theme: str | None = None,
    impact: Literal["fort", "moyen", "faible"] | None = None,
    doc_id: str | None = None,
    q: str | None = None,
    limit: int = Query(100, ge=1, le=2000),
    offset: int = Query(0, ge=0),
) -> dict:
    rows = []
    with open(_regwatch_file(svc, "requirements.jsonl"), encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if theme and r["theme"] != theme or impact and r["impact"] != impact or doc_id and r["doc_id"] != doc_id:
                continue
            if q and q.lower() not in r["obligation_en"].lower():
                continue
            rows.append(r)
    return {
        "total": len(rows),
        "items": rows[offset : offset + limit],
        "note": "Exigences extraites par règles, non validées par un juriste.",
    }


@app.get("/evaluation")
def evaluation() -> dict[str, str]:
    """Markdown tables written by the evaluation scripts (never edited by hand)."""
    names = ("retrieval", "risk_model", "agent_eval", "faithfulness")
    return {
        n: (EVAL_RESULTS / f"{n}.md").read_text(encoding="utf-8") for n in names if (EVAL_RESULTS / f"{n}.md").exists()
    }


@app.get("/demo/ground-truth/{tx_id}")
def ground_truth(tx_id: int, svc: Svc) -> dict:
    """Demo only: lets the UI reveal the Elliptic label AFTER a report. Never called by the agents."""
    if not svc.cfg.demo.reveal_ground_truth:
        raise HTTPException(403, "révélation de la vérité terrain désactivée (demo.reveal_ground_truth)")
    try:
        return {"tx_id": tx_id, "label": svc.ground_truth(tx_id)}
    except KeyError as exc:
        raise HTTPException(404, f"transaction {tx_id} inconnue") from exc
