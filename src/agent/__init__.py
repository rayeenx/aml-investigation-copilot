"""Investigation agents (prosecution + Red Team), guardrails, deterministic triage policy, audit log and export.

Data flow for one transaction::

    RiskReport (code) -> facts + retrieved passages -> prosecution agent (LLM) -> guardrails
                                                    -> Red Team agent (LLM)    -> guardrails
                      -> policy (code: recommendation, confidence) -> InvestigationReport -> audit log + export

The LLM only writes arguments and short syntheses. Every number, article and
citation it writes is checked by code against the inputs; the recommendation
and the confidence level are computed by rules from ``config.yaml``.
"""
