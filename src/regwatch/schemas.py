"""Pydantic models of the regulatory watch."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Theme = Literal[
    "declaration_soupcon",
    "transferts_crypto",
    "sanctions_gel",
    "surveillance_transactions",
    "kyc_vigilance",
    "conservation_donnees",
    "gouvernance_controle_interne",
    "supervision_autorites",
    "autre",
]
Impact = Literal["faible", "moyen", "fort"]
Modality = Literal["obligation", "interdiction", "recommandation"]
Step = Literal[
    "collecte_kyc",
    "analyse_transactions",
    "analyse_contreparties",
    "qualification_soupcon",
    "declaration_crf",
    "conservation_dossier",
    "gouvernance",
]

THEME_LABELS: dict[str, str] = {
    "declaration_soupcon": "Déclaration de soupçon",
    "transferts_crypto": "Transferts de crypto-actifs (règle de voyage)",
    "sanctions_gel": "Sanctions financières et gel des avoirs",
    "surveillance_transactions": "Surveillance des transactions",
    "kyc_vigilance": "KYC / vigilance à l'égard de la clientèle",
    "conservation_donnees": "Conservation des données",
    "gouvernance_controle_interne": "Gouvernance et contrôle interne",
    "supervision_autorites": "Supervision et autorités",
    "autre": "Autre",
}
STEP_LABELS: dict[str, str] = {
    "collecte_kyc": "Collecte et mise à jour KYC",
    "analyse_transactions": "Analyse des transactions",
    "analyse_contreparties": "Analyse des contreparties",
    "qualification_soupcon": "Qualification du soupçon",
    "declaration_crf": "Déclaration à la CRF",
    "conservation_dossier": "Conservation du dossier",
    "gouvernance": "Gouvernance / dispositif",
}


class LLMReview(BaseModel):
    """Optional second opinion from the LLM; the rule-based fields are never overwritten."""

    summary_fr: str
    theme: Theme
    impact: Impact
    agrees_with_rules: bool
    model: str | None = None


class Requirement(BaseModel):
    req_id: str = Field(description="<chunk_id>#s<n>, stable across runs on the same index")
    doc_id: str
    publisher: str
    document: str
    reference: str
    section: str
    chunk_id: str
    url: str | None = None
    obligation_en: str = Field(description="Verbatim source sentence")
    modality: Modality
    subject: str | None = Field(description="Entity targeted by the obligation (None if not identifiable)")
    entities: list[str] = Field(description="Every entity mentioned, the subject first")
    theme: Theme
    theme_rule: str
    impact: Impact
    impact_rule: str
    investigation_steps: list[Step]
    llm_review: LLMReview | None = None
    status: Literal["non_validee", "validee", "rejetee"] = "non_validee"


class Deadline(BaseModel):
    document: str
    reference: str
    chunk_id: str
    date: str = Field(description="ISO date")
    date_fr: str
    extract: str
    in_force: bool
    scope: str


class Alert(BaseModel):
    kind: Literal["echeance", "derive", "declaration_a_etudier", "revue_manuelle", "escalade"]
    severity: Literal["info", "attention", "critique"]
    title: str
    detail: str
    tx_id: int | None = None
    run_id: str | None = None
    source: str | None = None


class FollowUpAction(BaseModel):
    tx_id: int
    run_id: str
    generated_at: str
    suggested_action: str
    steps: list[Step]
    requirements: list[str] = Field(description="req_id of the high-impact requirements linked to these steps")
    drift: bool


class Dashboard(BaseModel):
    generated_at: str
    requirements_total: int
    by_impact: dict[str, int]
    by_theme: dict[str, int]
    by_document: dict[str, int]
    by_step: dict[str, int]
    theme_impact_matrix: dict[str, dict[str, int]]
    deadlines: list[Deadline]
    investigations_total: int
    investigations_by_action: dict[str, int]
    alerts: list[Alert]
    actions: list[FollowUpAction]
    labels: dict[str, dict[str, str]]
    note: str
