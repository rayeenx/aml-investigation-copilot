"""Light regulatory watch: requirements extracted from the FATF / EUR-Lex corpus, classified, linked to the
investigation steps, and turned into dashboard data together with the investigation audit log.

Extraction and classification are rule-based (reproducible, testable, free); an optional LLM pass adds a
French one-line summary and a second opinion on theme/impact, never replacing the rule output.
Every requirement keeps the verbatim source sentence and its chunk id. Nothing is human-validated:
``status`` stays ``non_validee`` until a reviewer checks it.
"""
