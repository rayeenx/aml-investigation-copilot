"""Deterministic triage: recommendation and confidence level.

The LLM never chooses these. Same inputs -> same output, and the rule that fired is
written in the report so a reviewer can check it against ``config.yaml``.

Recommendation (first matching rule wins):
* R0 - investigation refused (insufficient sources): no recommendation, manual review.
* R1 - score percentile >= ``str_min_percentile``, at least ``str_min_charges`` verified charges, no drift and
       no strong mitigating argument -> "déclaration de soupçon à étudier".
* R2 - score percentile >= ``escalate_min_percentile`` or at least ``escalate_min_charges`` verified charges
       -> "escalader".
* R3 - otherwise -> "classer".

Confidence in the report (not in the guilt of anyone) starts at "eleve" and is capped by:
* drift period -> "faible" (the model's precision collapses);
* insufficient sources -> "faible";
* training-period time step, fewer than 2 verified citations, an argument rejected by the guardrails,
  or a strong mitigating argument -> at most "moyen".
"""

from __future__ import annotations

from src.agent.schemas import ACTION_LABELS, ChargeArgument, Confidence, DischargeArgument, Recommendation
from src.config import RecommendationConfig
from src.risk.schemas import RiskScore

_ORDER = {"faible": 0, "moyen": 1, "eleve": 2}


def recommend(
    risk: RiskScore,
    charges: list[ChargeArgument],
    discharges: list[DischargeArgument],
    refused: bool,
    cfg: RecommendationConfig,
) -> Recommendation:
    pct = risk.score_percentile_train
    n = len(charges)
    strong = [d for d in discharges if d.strength == "forte"]
    if refused:
        return Recommendation(
            action=None,
            intitule="Aucune recommandation : revue manuelle requise",
            rule="R0",
            rationale="Les sources récupérées ne permettent pas d'étayer une note d'enquête citée.",
        )
    if pct >= cfg.str_min_percentile and n >= cfg.str_min_charges and not risk.after_drift and not strong:
        return Recommendation(
            action="declaration_de_soupcon_a_etudier",
            intitule=ACTION_LABELS["declaration_de_soupcon_a_etudier"],
            rule="R1",
            rationale=(
                f"Score supérieur à {pct:.1f} % des transactions d'entraînement (seuil {cfg.str_min_percentile:g}), "
                f"{n} arguments à charge vérifiés (minimum {cfg.str_min_charges}), hors période de dérive et sans "
                "argument à décharge de force « forte »."
            ),
        )
    reasons = []
    if pct >= cfg.escalate_min_percentile:
        reasons.append(
            f"score supérieur à {pct:.1f} % des transactions d'entraînement (seuil {cfg.escalate_min_percentile:g})"
        )
    if n >= cfg.escalate_min_charges:
        reasons.append(f"{n} arguments à charge vérifiés (seuil {cfg.escalate_min_charges})")
    if reasons:
        blockers = []
        if risk.after_drift:
            blockers.append("période de dérive")
        if strong:
            blockers.append(f"{len(strong)} argument(s) à décharge de force « forte »")
        extra = (
            f" La règle R1 n'est pas applicable : {', '.join(blockers)}."
            if blockers and pct >= cfg.str_min_percentile
            else ""
        )
        return Recommendation(
            action="escalader",
            intitule=ACTION_LABELS["escalader"],
            rule="R2",
            rationale="Escalade suggérée : " + " ; ".join(reasons) + "." + extra,
        )
    return Recommendation(
        action="classer",
        intitule=ACTION_LABELS["classer"],
        rule="R3",
        rationale=(
            f"Score supérieur à {pct:.1f} % des transactions d'entraînement, sous le seuil d'escalade "
            f"({cfg.escalate_min_percentile:g}), et {n} argument(s) à charge vérifié(s) "
            f"(seuil {cfg.escalate_min_charges})."
        ),
    )


def confidence(
    risk: RiskScore,
    n_verified_citations: int,
    n_rejected_arguments: int,
    discharges: list[DischargeArgument],
    refused: bool,
    ap_from_drift: float | None = None,
) -> Confidence:
    level = "eleve"
    reasons: list[str] = []

    def cap(to: str, why: str) -> None:
        nonlocal level
        if _ORDER[to] < _ORDER[level]:
            level = to
        reasons.append(why)

    if refused:
        cap("faible", "Sources insuffisantes : aucun argument à charge n'a pu être étayé par une citation vérifiée.")
    if risk.after_drift:
        perf = (
            f" (average precision mesurée sur cette période : {ap_from_drift:.3f})" if ap_from_drift is not None else ""
        )
        cap("faible", f"Transaction postérieure au choc de marché : la précision du modèle s'effondre{perf}.")
    if risk.period == "train":
        cap(
            "moyen",
            "Pas de temps de la période d'entraînement : les performances du modèle ont été mesurées sur des "
            "périodes postérieures, pas sur celle-ci.",
        )
    if not refused and n_verified_citations < 2:
        cap("moyen", f"Seulement {n_verified_citations} citation(s) vérifiée(s).")
    if n_rejected_arguments:
        cap("moyen", f"{n_rejected_arguments} argument(s) de l'IA rejeté(s) par les contrôles automatiques.")
    if any(d.strength == "forte" for d in discharges):
        cap("moyen", "Au moins un argument à décharge de force « forte ».")
    if not reasons:
        reasons.append("Aucun facteur de réduction : hors dérive, hors période d'entraînement, citations vérifiées.")
    return Confidence(level=level, reasons=reasons)
