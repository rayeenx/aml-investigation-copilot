"""Regulatory watch: rule-based extraction, classification, deadlines, dashboard and the optional LLM review."""

from __future__ import annotations

import json
from datetime import date

from src.agent.corpus import CorpusInfo
from src.rag.schemas import Chunk
from src.regwatch.dashboard import build_dashboard, linked_requirements
from src.regwatch.extract import classify_impact, classify_theme, entities_of, extract_deadlines, extract_requirements
from src.regwatch.llm_review import review
from src.regwatch.schemas import Dashboard, Requirement


def chunk(chunk_id: str, text: str, section: str = "CHAPTER V > Article 69 - Reporting of suspicions") -> Chunk:
    return Chunk(chunk_id=chunk_id, doc_id=chunk_id.split(":")[0], title="T", section=section, text=text, n_tokens=50)


CHUNKS = [
    chunk(
        "eu-amlr-2024-1624:art69:1",
        "1. Obliged entities shall report to the FIU, on their own initiative, any suspicious transaction. "
        "2. Member States shall designate an authority responsible for the register.",
    ),
    # overlapping chunk repeating a sentence: extracted once
    chunk(
        "eu-amlr-2024-1624:art69:2",
        "Obliged entities shall report to the FIU, on their own initiative, any suspicious transaction.",
    ),
    chunk("eu-amlr-2024-1624:rct12:1", "Obliged entities shall be subject to this recital that is not binding at all."),
    chunk(
        "eu-amld-2015-849:art8:1",
        "Member States shall require obliged entities to take appropriate steps to identify and assess the risks.",
        "CHAPTER II > Article 8",
    ),
    chunk(
        "eu-amlr-2024-1624:art90:1",
        "This Regulation shall enter into force on the twentieth day following that of its publication. "
        "It shall apply from 10 July 2027, except in relation to obliged entities referred to in Article 3, "
        "to which it shall apply from 10 July 2029.",
        "CHAPTER IX > Article 90",
    ),
    chunk(
        "eu-tfr-2023-1113:art38:2",
        "By 30 December 2024, EBA shall issue guidelines on risk variables to be taken into account by "
        "crypto-asset service providers when entering into business relationships.",
        "Article 38",
    ),
    chunk(
        "fatf-va-rba-2021:p63:1", "VASPs should monitor transactions to and from unhosted wallets on a risk basis.", "p"
    ),
    chunk(
        "fatf-va-rba-2021:p63:2", "It should be noted that this section is descriptive and long enough to pass.", "p"
    ),
    chunk("fatf-pml-2018:p10:1", "Countries should do something, but typology reports are not requirements here.", "p"),
]


def reqs() -> list[Requirement]:
    return extract_requirements(CHUNKS, CorpusInfo([]))


def test_extraction_scope_and_dedup():
    by_id = {r.req_id: r for r in reqs()}
    texts = [r.obligation_en for r in by_id.values()]
    assert sum("report to the FIU" in t for t in texts) == 1  # overlap deduplicated
    assert not any(r.chunk_id.startswith("eu-amlr-2024-1624:rct") for r in by_id.values())  # recitals skipped
    assert not any("enter into force" in t or "apply from" in t for t in texts)  # final provisions skipped
    assert not any(r.doc_id == "fatf-pml-2018" for r in by_id.values())  # typology report skipped
    assert not any("It should be noted" in t for t in texts)  # FATF sentence without an actor
    assert all(r.status == "non_validee" for r in by_id.values())
    for r in by_id.values():  # verbatim: the requirement is a sentence of its chunk
        assert r.obligation_en in next(c.text for c in CHUNKS if c.chunk_id == r.chunk_id)


def test_classification_rules():
    str_req = next(r for r in reqs() if r.obligation_en.startswith("Obliged entities shall report"))
    assert (str_req.subject, str_req.theme, str_req.impact, str_req.modality) == (
        "Entités assujetties",
        "declaration_soupcon",
        "fort",
        "obligation",
    )
    assert str_req.investigation_steps == ["qualification_soupcon", "declaration_crf"]
    assert str_req.reference == "Article 69" and "I1" in str_req.impact_rule

    eba = next(r for r in reqs() if "EBA" in r.obligation_en)
    assert eba.subject.startswith("Autorités européennes") and eba.impact != "fort"  # providers only mentioned

    amld = next(r for r in reqs() if r.doc_id == "eu-amld-2015-849")
    assert amld.subject == "Entités assujetties" and "transposition" in amld.impact_rule

    vasp = next(r for r in reqs() if r.doc_id == "fatf-va-rba-2021")
    assert vasp.modality == "recommandation" and vasp.theme == "transferts_crypto" and vasp.impact == "moyen"

    register = next(r for r in reqs() if "designate an authority" in r.obligation_en)
    # no keyword in the sentence: the theme falls back on the article title ("Reporting of suspicions")
    assert register.subject == "États membres" and register.theme_rule.startswith("T1b")
    assert register.impact == "moyen" and "I2" in register.impact_rule  # investigation theme, via an authority


def test_rule_units():
    subject, ents, _ = entities_of("The FIU shall share information with obliged entities.", 8)
    assert subject.startswith("CRF") and ents[1] == "Entités assujetties"
    assert entities_of("A suspicion shall be based on facts.", 12)[0] is None
    assert classify_theme("Obliged entities shall not disclose to the customer", "x")[0] == "declaration_soupcon"
    assert classify_theme("nothing here", "Article 40 - Record-keeping")[1].startswith("T6b")
    assert classify_impact("Entités assujetties", "kyc_vigilance", "obligation")[0] == "fort"
    assert classify_impact("Entités assujetties", "kyc_vigilance", "recommandation")[0] == "moyen"
    assert classify_impact(None, "autre", "obligation")[0] == "faible"


def test_deadlines_are_verbatim_and_dated():
    ds = extract_deadlines(CHUNKS, CorpusInfo([]), today=date(2026, 12, 5))
    assert [d.date for d in ds] == ["2027-07-10", "2029-07-10"]
    assert ds[0].date_fr == "10 juillet 2027" and not ds[0].in_force and ds[0].scope == "général"
    assert ds[1].scope.startswith("partiel")
    assert all("apply from" in d.extract for d in ds)
    assert extract_deadlines(CHUNKS, CorpusInfo([]), today=date(2030, 1, 1))[0].in_force


def _record(tx: int, action: str | None, drift: bool, ts: str, status: str = "complet") -> dict:
    return {
        "tx_id": tx,
        "run_id": f"run-{tx}-{ts}",
        "timestamp": ts,
        "status": status,
        "report": {
            "summary": "résumé",
            "drift_warning": "AVERTISSEMENT DE DÉRIVE" if drift else None,
            "recommendation": {"action": action, "intitule": str(action), "rationale": "règle"},
        },
    }


def test_dashboard_links_investigations_to_requirements():
    rs = reqs()
    records = [
        _record(1, "escalader", False, "2026-12-01T10:00:00"),
        _record(1, "declaration_de_soupcon_a_etudier", False, "2026-12-02T10:00:00"),  # latest run wins
        _record(2, None, True, "2026-12-03T10:00:00", status="refus_sources_insuffisantes"),
        _record(3, "classer", False, "2026-12-03T11:00:00"),
        {"tx_id": 4, "status": "erreur", "timestamp": "2026-12-03T12:00:00"},  # errors are ignored
    ]
    dash = build_dashboard(rs, extract_deadlines(CHUNKS, CorpusInfo([]), today=date(2026, 12, 5)), records)
    assert Dashboard.model_validate_json(dash.model_dump_json()) == dash
    assert dash.investigations_total == 3
    assert dash.investigations_by_action == {"declaration_de_soupcon_a_etudier": 1, "revue_manuelle": 1, "classer": 1}
    kinds = [a.kind for a in dash.alerts]
    assert kinds[0] == "declaration_a_etudier"  # critical first
    assert {"derive", "revue_manuelle", "echeance"} <= set(kinds)
    assert {a.tx_id for a in dash.actions} == {1, 2}  # nothing to follow up on a closed case
    str_action = next(a for a in dash.actions if a.tx_id == 1)
    assert "eu-amlr-2024-1624:art69:1#s2" in str_action.requirements
    assert sum(dash.by_impact.values()) == dash.requirements_total == len(rs)


def test_linked_requirements_only_high_impact_and_one_per_article():
    rs = reqs()
    linked = linked_requirements(rs, ["qualification_soupcon"])
    assert linked and all(next(r for r in rs if r.req_id == i).impact == "fort" for i in linked)
    assert linked_requirements(rs, ["gouvernance"]) == []


class ScriptedLLM:
    model = "scripted"

    def __init__(self, reply: dict) -> None:
        self.reply = json.dumps(reply)
        self.calls = 0

    def complete(self, messages, *, json_mode=False):
        self.calls += 1
        return self.reply


def test_llm_review_never_overrides_rules_and_checks_numbers(tmp_path):
    rs = reqs()
    target = next(r for r in rs if r.impact == "fort")
    other = Requirement.model_validate(
        {**target.model_dump(), "req_id": "x#s1", "obligation_en": "Obliged entities shall keep records for 5 years."}
    )
    rs.append(other)
    llm = ScriptedLLM(
        {
            "items": [
                {
                    "req_id": target.req_id,
                    "summary_fr": "Les assujettis déclarent les soupçons à la CRF.",
                    "theme": "kyc_vigilance",
                    "impact": "fort",
                },
                {
                    "req_id": "x#s1",
                    "summary_fr": "Conserver les dossiers 10 ans.",
                    "theme": "conservation_donnees",
                    "impact": "fort",
                },
            ]
        }
    )
    reviewed, rejected = review(rs, llm, tmp_path / "cache.jsonl", limit=10)
    assert target.theme == "declaration_soupcon"  # rule output untouched
    assert target.llm_review and not target.llm_review.agrees_with_rules
    assert other.llm_review is None and rejected >= 1  # "10 ans" is not in the source sentence ("5 years")
    calls = llm.calls
    fresh = reqs()
    review(fresh, llm, tmp_path / "cache.jsonl", limit=1)
    assert llm.calls == calls and fresh[0].llm_review is not None  # served from the cache


def test_rule_fixes_found_by_the_llm_second_opinion():
    # FATF "should not" stays a (non-binding) recommendation
    fatf = extract_requirements(
        [chunk("fatf-va-rba-2021:p7:2", "VASPs should not be exempted from the travel rule requirements at all.", "p")],
        CorpusInfo([]),
    )[0]
    assert fatf.modality == "recommandation" and fatf.impact != "fort"
    # the main clause decides, not one item of the enumerated list
    cdd = (
        "Obliged entities shall apply customer due diligence measures in the following circumstances: "
        "(a) when establishing a business relationship; (b) when there is a suspicion of money laundering."
    )
    assert classify_theme(cdd, "x")[0] == "kyc_vigilance"
    # monitoring of policies is governance, monitoring of transactions is surveillance
    gov = (
        "Obliged entities shall obtain approval from their senior management for the policies and procedures "
        "and shall monitor and enhance them."
    )
    assert classify_theme(gov, "x")[0] == "gouvernance_controle_interne"
    assert (
        classify_theme("Obliged entities shall monitor the transactions of the customer.", "x")[0]
        == "surveillance_transactions"
    )
    assert (
        classify_theme("They shall perform transaction monitoring on a risk basis.", "x")[0]
        == "surveillance_transactions"
    )
