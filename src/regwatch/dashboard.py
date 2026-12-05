"""Dashboard data: requirements x investigations (audit log) -> KPIs, alerts and follow-up actions.

Plain JSON so that the Streamlit page of phase 6 only has to display it.
"""

from __future__ import annotations

from collections import Counter
from datetime import UTC, datetime

from src.regwatch.schemas import (
    STEP_LABELS,
    THEME_LABELS,
    Alert,
    Dashboard,
    Deadline,
    FollowUpAction,
    Requirement,
    Step,
)

# Investigation outcome -> investigation steps that the follow-up touches
ACTION_STEPS: dict[str, list[Step]] = {
    "declaration_de_soupcon_a_etudier": ["qualification_soupcon", "declaration_crf", "conservation_dossier"],
    "escalader": ["analyse_transactions", "analyse_contreparties", "collecte_kyc"],
    "revue_manuelle": ["analyse_transactions", "analyse_contreparties"],
}
_DOC_PRIORITY = {"eu-amlr-2024-1624": 0, "eu-tfr-2023-1113": 1, "eu-amld-2015-849": 2}
MAX_LINKED = 5


def latest_investigations(records: list[dict]) -> list[dict]:
    """Last finished run per transaction (errors are ignored)."""
    latest: dict[int, dict] = {}
    for rec in records:
        if rec.get("status") in ("complet", "refus_sources_insuffisantes") and "report" in rec:
            latest[rec["tx_id"]] = rec
    return sorted(latest.values(), key=lambda r: r["timestamp"], reverse=True)


def linked_requirements(requirements: list[Requirement], steps: list[Step]) -> list[str]:
    """High-impact requirements touching ``steps``, binding EU law first."""
    pool = [r for r in requirements if r.impact == "fort" and set(r.investigation_steps) & set(steps)]
    pool.sort(key=lambda r: (_DOC_PRIORITY.get(r.doc_id, 9), -len(set(r.investigation_steps) & set(steps)), r.req_id))
    chosen, seen_refs = [], set()
    for r in pool:  # one requirement per article keeps the list readable
        if (r.doc_id, r.reference) in seen_refs:
            continue
        seen_refs.add((r.doc_id, r.reference))
        chosen.append(r.req_id)
        if len(chosen) == MAX_LINKED:
            break
    return chosen


def build_dashboard(requirements: list[Requirement], deadlines: list[Deadline], records: list[dict]) -> Dashboard:
    by_theme = Counter(r.theme for r in requirements)
    matrix = {t: {i: 0 for i in ("fort", "moyen", "faible")} for t in THEME_LABELS}
    for r in requirements:
        matrix[r.theme][r.impact] += 1
    by_step = Counter(s for r in requirements for s in r.investigation_steps)

    alerts: list[Alert] = []
    for d in deadlines:
        if not d.in_force:
            alerts.append(
                Alert(
                    kind="echeance",
                    severity="attention",
                    title=f"Application à partir du {d.date_fr}",
                    detail=f"{d.document}, {d.reference} ({d.scope}) : « {d.extract} »",
                    source=d.chunk_id,
                )
            )

    investigations = latest_investigations(records)
    actions: list[FollowUpAction] = []
    by_action: Counter = Counter()
    for rec in investigations:
        rep = rec["report"]
        rec_action = rep["recommendation"]["action"] or "revue_manuelle"
        by_action[rec_action] += 1
        drift = rep.get("drift_warning") is not None
        tx, run = rec["tx_id"], rec["run_id"]
        if drift:
            alerts.append(
                Alert(
                    kind="derive",
                    severity="attention",
                    title=f"Transaction {tx} : score en période de dérive",
                    detail=rep["drift_warning"],
                    tx_id=tx,
                    run_id=run,
                )
            )
        if rec_action == "declaration_de_soupcon_a_etudier":
            alerts.append(
                Alert(
                    kind="declaration_a_etudier",
                    severity="critique",
                    title=f"Transaction {tx} : déclaration de soupçon à étudier",
                    detail=rep["recommendation"]["rationale"],
                    tx_id=tx,
                    run_id=run,
                )
            )
        elif rec_action == "revue_manuelle":
            alerts.append(
                Alert(
                    kind="revue_manuelle",
                    severity="attention",
                    title=f"Transaction {tx} : revue manuelle (sources insuffisantes)",
                    detail=rep["summary"],
                    tx_id=tx,
                    run_id=run,
                )
            )
        elif rec_action == "escalader":
            alerts.append(
                Alert(
                    kind="escalade",
                    severity="info",
                    title=f"Transaction {tx} : escalade suggérée",
                    detail=rep["recommendation"]["rationale"],
                    tx_id=tx,
                    run_id=run,
                )
            )
        if rec_action in ACTION_STEPS:
            steps = ACTION_STEPS[rec_action]
            actions.append(
                FollowUpAction(
                    tx_id=tx,
                    run_id=run,
                    generated_at=rec["timestamp"],
                    suggested_action=rep["recommendation"]["intitule"],
                    steps=steps,
                    requirements=linked_requirements(requirements, steps),
                    drift=drift,
                )
            )

    severity = {"critique": 0, "attention": 1, "info": 2}
    alerts.sort(key=lambda a: severity[a.severity])
    return Dashboard(
        generated_at=datetime.now(UTC).isoformat(timespec="seconds"),
        requirements_total=len(requirements),
        by_impact=dict(Counter(r.impact for r in requirements)),
        by_theme=dict(by_theme.most_common()),
        by_document=dict(Counter(r.document for r in requirements).most_common()),
        by_step={s: by_step.get(s, 0) for s in STEP_LABELS},
        theme_impact_matrix=matrix,
        deadlines=deadlines,
        investigations_total=len(investigations),
        investigations_by_action=dict(by_action),
        alerts=alerts,
        actions=actions,
        labels={"themes": THEME_LABELS, "steps": STEP_LABELS},
        note=(
            "Exigences extraites et classées automatiquement par règles (non validées par un juriste). "
            "Chaque exigence conserve la phrase source mot pour mot et son identifiant de passage."
        ),
    )
