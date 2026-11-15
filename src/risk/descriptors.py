"""Graph descriptors and their translation into words.

Elliptic's 165 features are anonymous, so the only behaviour that can be described
honestly comes from the transaction graph (same-time-step edges) and from the
model's own outputs. Each descriptor is turned into:

* a French statement for the analyst, and
* an English retrieval query written in FATF vocabulary - graph jargon such as
  "fan-out" or "peeling chain" retrieves nothing from the corpus (phase-2 finding).

The queries were checked against the index with ``scripts.search``; see the
comments next to each template for the passage they land on.
"""

from __future__ import annotations

import numpy as np

from src.config import RiskConfig
from src.risk.schemas import BehaviourStatement, GraphDescriptors, RiskScore
from src.risk.store import EllipticStore

MAX_CHAIN = 50

# pattern -> (English retrieval query, passage it was verified to retrieve)
QUERIES = {
    # fatf-va-redflags-2020:p7:4 (structuring / many small amounts)
    "many_destinations": "funds split into many smaller transfers sent to multiple addresses",
    # fatf-va-redflags-2020:p10:1 (transactions concerning all users: many sources, no rationale)
    "many_sources": "account receives funds from many different sources in a short period and moves them onward",
    # fatf-va-redflags-2020:p8:1 / p7:4 (multiple immediate onward transfers)
    "pass_through": "funds immediately transferred onward through a series of intermediary addresses",
    # fatf-va-rba-2021:p18:1 / fatf-va-redflags-2020:p19:1 (risk factors, counterparties)
    "high_risk_counterparties": "transactions with counterparties associated with illicit activity or high risk",
}

CAVEATS = [
    "Les pas de temps Elliptic durent environ deux semaines : la vitesse exacte des mouvements "
    "(délai de détention, enchaînement intra-journalier) n'est pas mesurable.",
    "Les 165 caractéristiques du modèle sont anonymisées : on sait seulement que les 93 premières "
    "décrivent la transaction et les 72 suivantes son voisinage à un saut.",
    "Le graphe ne contient que des liens entre transactions du même pas de temps ; "
    "les flux antérieurs ou postérieurs à la fenêtre sont invisibles.",
    "Le score est une probabilité produite par un modèle statistique entraîné sur des données passées ; "
    "il ne constitue ni une preuve ni une décision.",
]


def chain_length(store: EllipticStore, pos: int, limit: int = MAX_CHAIN) -> int:
    """Number of consecutive single-input single-output hops around ``pos`` (1 = only itself)."""

    def is_hop(p: int) -> bool:
        return store.in_degree[p] == 1 and store.out_degree[p] == 1

    if not is_hop(pos):
        return 0
    length, seen = 1, {pos}
    for step in (store.predecessors, store.successors):
        cur = pos
        while length < limit:
            nxt = int(step(cur)[0])
            if nxt in seen or not is_hop(nxt):
                break
            seen.add(nxt)
            length += 1
            cur = nxt
    return length


def graph_descriptors(store: EllipticStore, pos: int, cfg: RiskConfig) -> GraphDescriptors:
    preds, succs = store.predecessors(pos), store.successors(pos)
    neighbours = np.unique(np.concatenate([preds, succs]))
    threshold = store.score_at_percentile(cfg.high_risk_percentile)
    in_thr = max(store.degree_threshold("in", cfg.fan_percentile), 2)
    out_thr = max(store.degree_threshold("out", cfg.fan_percentile), 2)
    scores = store.scores[neighbours] if len(neighbours) else np.array([], dtype=np.float32)
    n_high = int((scores > threshold).sum())
    in_deg, out_deg = int(len(preds)), int(len(succs))
    return GraphDescriptors(
        in_degree=in_deg,
        out_degree=out_deg,
        n_counterparties=int(len(neighbours)),
        n_high_risk_counterparties=n_high,
        share_high_risk_counterparties=(n_high / len(neighbours)) if len(neighbours) else 0.0,
        max_counterparty_score=float(scores.max()) if len(scores) else None,
        high_risk_threshold=threshold,
        in_degree_threshold=in_thr,
        out_degree_threshold=out_thr,
        many_sources=in_deg >= in_thr,
        many_destinations=out_deg >= out_thr,
        pass_through=in_deg == 1 and out_deg == 1,
        chain_length=chain_length(store, pos),
    )


def describe(risk: RiskScore, g: GraphDescriptors, cfg: RiskConfig) -> list[BehaviourStatement]:
    """Deterministic templates. Order: graph patterns first, then model context."""
    out: list[BehaviourStatement] = []
    pct = int(round(100 - cfg.fan_percentile))
    if g.many_destinations:
        out.append(
            BehaviourStatement(
                pattern="many_destinations",
                statement_fr=(
                    f"Les fonds sont éclatés vers {g.out_degree} transactions destinataires distinctes "
                    f"(parmi les {pct} % de transactions du graphe ayant le plus de sorties, "
                    f"seuil {g.out_degree_threshold})."
                ),
                query_en=QUERIES["many_destinations"],
                evidence=["graph.out_degree", "graph.out_degree_threshold"],
            )
        )
    if g.many_sources:
        out.append(
            BehaviourStatement(
                pattern="many_sources",
                statement_fr=(
                    f"La transaction regroupe des fonds provenant de {g.in_degree} transactions sources distinctes "
                    f"(parmi les {pct} % de transactions du graphe ayant le plus d'entrées, "
                    f"seuil {g.in_degree_threshold})."
                ),
                query_en=QUERIES["many_sources"],
                evidence=["graph.in_degree", "graph.in_degree_threshold"],
            )
        )
    if g.pass_through:
        chain = (
            f" Elle s'inscrit dans une chaîne de {g.chain_length} transferts successifs de ce type."
            if g.chain_length > 1
            else ""
        )
        out.append(
            BehaviourStatement(
                pattern="pass_through",
                statement_fr="Les fonds ne font que transiter : une seule transaction source, une seule destination, "
                "sans autre activité visible." + chain,
                query_en=QUERIES["pass_through"],
                evidence=["graph.in_degree", "graph.out_degree", "graph.chain_length"],
            )
        )
    if g.n_high_risk_counterparties:
        out.append(
            BehaviourStatement(
                pattern="high_risk_counterparties",
                statement_fr=(
                    f"{g.n_high_risk_counterparties} contrepartie(s) sur {g.n_counterparties} ont un score de risque "
                    f"supérieur à {g.high_risk_threshold:.2f}, c'est-à-dire parmi les "
                    f"{int(round(100 - cfg.high_risk_percentile))} % les plus élevés de la période d'entraînement "
                    f"(score maximal observé : {g.max_counterparty_score:.2f})."
                ),
                query_en=QUERIES["high_risk_counterparties"],
                evidence=[
                    "graph.n_high_risk_counterparties",
                    "graph.max_counterparty_score",
                    "graph.high_risk_threshold",
                ],
            )
        )
    if not out:
        out.append(
            BehaviourStatement(
                pattern="no_graph_pattern",
                statement_fr=(
                    f"Aucun motif de graphe notable : {g.in_degree} source(s), {g.out_degree} destination(s), "
                    "aucune contrepartie à score élevé."
                ),
                evidence=["graph.in_degree", "graph.out_degree", "graph.n_high_risk_counterparties"],
            )
        )

    # Model context (never a retrieval query)
    period_fr = {"train": "d'entraînement", "validation": "de validation", "test": "de test"}[risk.period]
    out.append(
        BehaviourStatement(
            pattern="model_context",
            statement_fr=(
                f"Score du modèle : {risk.score:.3f}, supérieur à {risk.score_percentile_train:.1f} % des transactions "
                f"de la période d'entraînement. Pas de temps {risk.time_step} (période {period_fr} du modèle). "
                f"{risk.local_share:.0%} de l'explication SHAP provient des caractéristiques propres de la "
                f"transaction, {risk.neighbourhood_share:.0%} de son voisinage."
            ),
            evidence=["risk.score", "risk.score_percentile_train", "risk.period", "risk.local_share"],
        )
    )
    if risk.after_drift:
        out.append(
            BehaviourStatement(
                pattern="concept_drift",
                statement_fr=(
                    f"Attention : pas de temps {risk.time_step}, soit après le pas {cfg.drift_time_step} "
                    "(fermeture d'un marché illicite majeur). Sur cette période la précision du modèle s'effondre "
                    "(voir eval/results/risk_model.md) ; un score élevé peut refléter une réorganisation globale "
                    "des flux plutôt qu'un comportement isolé."
                ),
                evidence=["risk.after_drift", "risk.time_step"],
            )
        )
    return out
