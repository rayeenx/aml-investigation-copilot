"""Pydantic models returned by the risk scorer. Everything here is derived from code, not from an LLM."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Period = Literal["train", "validation", "test"]
FeatureGroup = Literal["local", "neighbourhood"]


class ShapContribution(BaseModel):
    """One feature's contribution to the log-odds of the illicit class."""

    feature: str = Field(description="Anonymous Elliptic feature name, e.g. 'f53'")
    group: FeatureGroup
    value_z: float = Field(description="Standardised value: standard deviations from the training-period mean")
    percentile_train: float = Field(description="Percentile of the value among training-period transactions (0-100)")
    shap: float = Field(description="Log-odds contribution; positive pushes towards 'illicit'")


class RiskScore(BaseModel):
    tx_id: int
    score: float = Field(description="Model probability of the illicit class")
    score_percentile_train: float = Field(description="Percentile of the score among all training-period transactions")
    time_step: int
    period: Period = Field(description="Where the time step falls relative to the model's temporal split")
    after_drift: bool = Field(description="True from the dark-market shutdown time step on (model precision collapses)")
    base_value: float = Field(description="Log-odds of the average training transaction (SHAP expected value)")
    raw_score: float = Field(description="Log-odds for this transaction = base_value + sum of all SHAP values")
    top_contributions: list[ShapContribution]
    local_share: float = Field(description="Share of total |SHAP| carried by the transaction's own features")
    neighbourhood_share: float = Field(description="Share of total |SHAP| carried by one-hop aggregated features")


class GraphDescriptors(BaseModel):
    """Structure of the transaction's one-hop neighbourhood in the Elliptic graph (same time step only)."""

    in_degree: int = Field(description="Number of transactions whose outputs feed this one")
    out_degree: int = Field(description="Number of transactions that spend this one's outputs")
    n_counterparties: int = Field(description="Distinct neighbours (in or out)")
    n_high_risk_counterparties: int
    share_high_risk_counterparties: float
    max_counterparty_score: float | None = Field(
        description="Highest predicted score among neighbours, None if isolated"
    )
    high_risk_threshold: float = Field(description="Score above which a neighbour counts as high risk")
    in_degree_threshold: int = Field(description="In-degree at the configured graph percentile")
    out_degree_threshold: int
    many_sources: bool
    many_destinations: bool
    pass_through: bool = Field(description="Exactly one source and one destination")
    chain_length: int = Field(description="Consecutive pass-through hops this transaction belongs to (1 = itself)")


class BehaviourStatement(BaseModel):
    """A behaviour expressed in words: French for the analyst, English (FATF vocabulary) for retrieval."""

    pattern: str
    statement_fr: str
    query_en: str | None = Field(None, description="Retrieval query; None for context-only statements")
    evidence: list[str] = Field(default_factory=list, description="Report fields the statement is derived from")


class RiskReport(BaseModel):
    """Everything the agents may know about a transaction. No ground-truth label, by design."""

    risk: RiskScore
    graph: GraphDescriptors
    behaviour: list[BehaviourStatement]
    retrieval_queries: list[str]
    caveats: list[str] = Field(description="Fixed data limitations (French), supplied by code not by the LLM")
