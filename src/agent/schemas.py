"""Pydantic models: what the LLMs must return, and the final ``InvestigationReport``."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from src.risk.schemas import BehaviourStatement, GraphDescriptors, RiskScore

Strength = Literal["faible", "moyenne", "forte"]
Action = Literal["classer", "escalader", "declaration_de_soupcon_a_etudier"]
ConfidenceLevel = Literal["faible", "moyen", "eleve"]
Status = Literal["complet", "refus_sources_insuffisantes"]

ACTION_LABELS: dict[str, str] = {
    "classer": "Classer (pas d'action supplémentaire suggérée)",
    "escalader": "Escalader pour revue approfondie",
    "declaration_de_soupcon_a_etudier": "Déclaration de soupçon à étudier",
}

DISCLAIMER = (
    "Document d'aide à l'analyse produit automatiquement. Il ne constitue ni une preuve ni une décision : "
    "la qualification des faits et toute déclaration de soupçon relèvent de l'analyste et du responsable conformité."
)


# --------------------------------------------------------------------------- LLM outputs
class _LLMModel(BaseModel):
    model_config = ConfigDict(extra="ignore")  # unknown keys are dropped, never trusted


class LLMCitation(_LLMModel):
    chunk_id: str
    extrait: str = Field(description="Exact English excerpt copied from the passage")


class LLMCharge(_LLMModel):
    affirmation: str
    citations: list[LLMCitation] = Field(min_length=1)
    elements: list[str] = Field(min_length=1, description="Fact keys the statement relies on")


class ProsecutionOutput(_LLMModel):
    sources_suffisantes: bool
    arguments: list[LLMCharge] = []
    synthese: str = ""


class LLMDischarge(_LLMModel):
    argument: str
    force: Strength
    preuves: list[str] = Field(min_length=1, description="Fact keys the argument relies on")
    citations: list[LLMCitation] = []


class RedTeamOutput(_LLMModel):
    arguments: list[LLMDischarge] = []
    synthese: str = ""


# --------------------------------------------------------------------------- report
class Fact(BaseModel):
    key: str
    value: str


class VerifiedCitation(BaseModel):
    chunk_id: str
    doc_id: str
    publisher: str
    document: str
    reference: str = Field(description="Article / annex / recital / page, e.g. 'Article 69' or 'p. 7'")
    section: str
    extract: str = Field(description="Excerpt quoted by the agent, verified against the corpus")
    url: str | None = None


class ChargeArgument(BaseModel):
    statement: str
    citations: list[VerifiedCitation] = Field(min_length=1)
    evidence: list[Fact] = Field(min_length=1)


class DischargeArgument(BaseModel):
    statement: str
    strength: Strength
    evidence: list[Fact] = Field(min_length=1)
    citations: list[VerifiedCitation] = []


class RegulatoryReference(BaseModel):
    publisher: str
    document: str
    reference: str
    section: str
    url: str | None = None
    chunk_ids: list[str]
    fatf_recommendations: list[str] = Field(
        default_factory=list, description="FATF Recommendations named in the cited extracts (e.g. 'R.16')"
    )
    cited_by: list[Literal["charge", "decharge"]]


class Recommendation(BaseModel):
    action: Action | None = Field(description="None when the investigation was refused")
    intitule: str = Field(description="Display text of the suggested action")
    rule: str = Field(description="Id of the policy rule that fired")
    rationale: str


class Confidence(BaseModel):
    level: ConfidenceLevel
    reasons: list[str]


class GuardrailEvent(BaseModel):
    agent: Literal["systeme", "charge", "decharge"]
    check: str
    outcome: Literal["rejete", "corrige", "info"]
    detail: str


class Provenance(BaseModel):
    run_id: str
    generated_at: str
    git_commit: str | None
    llm_model: str | None
    lgbm_model_sha256: str | None
    elliptic_cache_created_at: str | None
    embedding_model: str | None
    index_chunks: int | None
    retrieval_mode: str
    audit_log: str


class InvestigationReport(BaseModel):
    tx_id: int
    status: Status
    summary: str
    risk: RiskScore
    graph: GraphDescriptors
    behaviour: list[BehaviourStatement]
    charges: list[ChargeArgument]
    discharges: list[DischargeArgument]
    prosecution_synthesis: str | None = None
    red_team_synthesis: str | None = None
    regulatory_basis: list[RegulatoryReference]
    confidence: Confidence
    recommendation: Recommendation
    drift_warning: str | None
    limitations: list[str]
    guardrails: list[GuardrailEvent]
    provenance: Provenance
    disclaimer: str = DISCLAIMER
