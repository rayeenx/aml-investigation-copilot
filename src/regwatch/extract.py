"""Rule-based extraction and classification of regulatory requirements.

* EU acts (AMLD, AMLR, TFR): sentences of the **articles** containing "shall" (recitals are not binding).
  Amending, definitional and entry-into-force sentences are skipped.
* FATF guidance (risk-based approach 2021, targeted update 2025): sentences with "should" whose subject is
  a country, a VASP, a financial institution, a supervisor... (typology reports are not requirements).

Each rule that classifies a requirement is written next to it (``theme_rule``, ``impact_rule``) so a
reviewer can see why it was put there.
"""

from __future__ import annotations

import re
from datetime import date

from src.agent.corpus import CorpusInfo, reference_label, unit_of
from src.rag.schemas import Chunk
from src.regwatch.schemas import Deadline, Modality, Requirement, Step

EU_DOCS = ("eu-amld-2015-849", "eu-amlr-2024-1624", "eu-tfr-2023-1113")
FATF_GUIDANCE = ("fatf-va-rba-2021", "fatf-va-update-2025")

_SENTENCE = re.compile(r"(?<=[.])\s+(?=[A-Z0-9(])")
_WORDS = re.compile(r"\w+")
_SKIP = re.compile(
    r"is (?:hereby )?amended|shall be (?:replaced|deleted|inserted|added)|is replaced by|is inserted|is deleted|"
    r"following definitions shall apply|shall enter into force|shall apply from|shall be repealed|"
    r"shall be construed|references to the repealed",
    re.IGNORECASE,
)
MIN_CHARS, MAX_CHARS = 40, 1500

# (French label, pattern); the first one found in the sentence before the modal verb is the subject
ENTITIES: list[tuple[str, re.Pattern]] = [
    ("Entités assujetties", re.compile(r"obliged entit", re.I)),
    (
        "PSCA (prestataires de services sur crypto-actifs)",
        re.compile(r"crypto-asset service provider|\bCASPs?\b", re.I),
    ),
    (
        "PSAV (prestataires de services d'actifs virtuels)",
        re.compile(r"\bVASPs?\b|virtual asset service provider", re.I),
    ),
    ("Prestataires de services de paiement", re.compile(r"payment service provider", re.I)),
    ("Établissements financiers et de crédit", re.compile(r"financial institution|credit institution|\bFIs\b", re.I)),
    ("CRF (cellules de renseignement financier)", re.compile(r"\bFIUs?\b|financial intelligence unit", re.I)),
    ("Autorités de surveillance", re.compile(r"supervisor|competent authorit", re.I)),
    ("Responsables conformité", re.compile(r"compliance (?:officer|manager)s?", re.I)),
    ("Autorités européennes (AMLA, EBA, ESMA)", re.compile(r"\bAMLA\b|\bthe Authority\b|\bEBA\b|\bESMA\b|\bESAs?\b")),
    ("Commission européenne", re.compile(r"\bthe Commission\b")),
    ("États membres", re.compile(r"Member States?\b")),
    ("Pays / juridictions", re.compile(r"\bcountr(?:y|ies)\b|\bjurisdictions?\b", re.I)),
]
DIRECTLY_OBLIGED = {
    "Entités assujetties",
    "PSCA (prestataires de services sur crypto-actifs)",
    "PSAV (prestataires de services d'actifs virtuels)",
    "Prestataires de services de paiement",
    "Établissements financiers et de crédit",
}

# (theme, rule id, pattern) - first match wins, most specific first
THEME_RULES: list[tuple[str, str, re.Pattern]] = [
    (
        "declaration_soupcon",
        "T1",
        re.compile(r"suspicio|suspicious|report(?:ing)? to the FIU|tipping.off|disclos|\bSTRs?\b", re.I),
    ),
    (
        "transferts_crypto",
        "T2",
        re.compile(r"transfers? of crypto-assets|self-hosted|unhosted|travel rule|originator|beneficiary VASP", re.I),
    ),
    ("sanctions_gel", "T3", re.compile(r"targeted financial sanctions|freez|restrictive measures|asset.freez", re.I)),
    (
        "surveillance_transactions",
        "T4",
        # "monitor" alone also covers monitoring of policies (governance): require what is monitored
        re.compile(
            r"monitor(?:ing)?\s+(?:of\s+)?(?:the\s+)?(?:transactions?|business relationships?|accounts?|activit)|"
            r"ongoing monitoring|transaction monitoring|unusual|complex.{0,40}transactions|scrutin|transaction pattern",
            re.I,
        ),
    ),
    (
        "kyc_vigilance",
        "T5",
        re.compile(
            r"due diligence|identif(?:y|ication) (?:the|of the) customer|beneficial owner|politically exposed|"
            r"verify(?:ing)? the identity|business relationship|\bKYC\b|\bCDD\b",
            re.I,
        ),
    ),
    ("conservation_donnees", "T6", re.compile(r"\brecords?\b|retain|retention|personal data|data protection", re.I)),
    (
        "gouvernance_controle_interne",
        "T7",
        re.compile(
            r"internal (?:control|polic|procedure)|compliance (?:officer|manager|function)|training|"
            r"senior management|risk assessment|policies and procedures",
            re.I,
        ),
    ),
    (
        "supervision_autorites",
        "T8",
        re.compile(r"supervis|penalt|administrative sanction|cooperat|competent authorit|\bthe Authority\b", re.I),
    ),
]
CORE_THEMES = {
    "declaration_soupcon",
    "transferts_crypto",
    "sanctions_gel",
    "surveillance_transactions",
    "kyc_vigilance",
}

THEME_STEPS: dict[str, list[Step]] = {
    "declaration_soupcon": ["qualification_soupcon", "declaration_crf"],
    "transferts_crypto": ["analyse_transactions", "analyse_contreparties"],
    "sanctions_gel": ["analyse_contreparties", "qualification_soupcon"],
    "surveillance_transactions": ["analyse_transactions"],
    "kyc_vigilance": ["collecte_kyc", "analyse_contreparties"],
    "conservation_donnees": ["conservation_dossier"],
    "gouvernance_controle_interne": ["gouvernance"],
    "supervision_autorites": [],
    "autre": [],
}

_MONTHS = {
    m: i
    for i, m in enumerate(
        "january february march april may june july august september october november december".split(), start=1
    )
}
_MONTHS_FR = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
_APPLY_FROM = re.compile(r"appl(?:y|ies) from (\d{1,2}) (\w+) (\d{4})", re.I)


def sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENTENCE.split(text) if s.strip()]


def _modal(sentence: str, eu: bool) -> tuple[Modality, int] | None:
    word = "shall" if eu else "should"
    m = re.search(rf"\b{word}(\s+not)?\b", sentence)
    if not m:
        return None
    if not eu:  # FATF guidance is never binding, "should not" included
        return "recommandation", m.start()
    return ("interdiction" if m.group(1) else "obligation"), m.start()


_TRANSPOSE = re.compile(r"Member States shall (?:require|ensure that|provide that)\s+(.{0,120})")


def entities_of(sentence: str, modal_pos: int) -> tuple[str | None, list[str], str]:
    """Return (subject, entities mentioned, how the subject was found).

    The subject is the entity mentioned closest before the modal verb; entities that only appear after it
    are mentioned, not targeted. Directive transposition ("Member States shall require obliged entities to")
    targets the entity named right after the verb.
    """
    m = _TRANSPOSE.search(sentence)
    if m:
        for label, pattern in ENTITIES:
            if label in DIRECTLY_OBLIGED and pattern.search(m.group(1)):
                others = [lb for lb, p in ENTITIES if p.search(sentence) and lb != label]
                return label, [label, *others], "transposition (« Member States shall require … »)"
    found = []
    for label, pattern in ENTITIES:
        hits = [h.start() for h in pattern.finditer(sentence)]
        if hits:
            before = [h for h in hits if h < modal_pos]
            found.append((0 if before else 1, -max(before) if before else min(hits), label))
    found.sort()
    subject = found[0][2] if found and found[0][0] == 0 else None
    how = "sujet avant le verbe modal" if subject else "aucun sujet identifiable"
    return subject, [label for *_, label in found], how


_LIST_START = re.compile(r":\s*\(?(?:a|i|1)\)")


def classify_theme(sentence: str, section: str) -> tuple[str, str]:
    """First matching rule on the main clause, then on the whole sentence, then on the article title.

    The main clause is the text before an enumerated list ("... in the following circumstances: (a) ..."),
    so that one list item (e.g. "(e) when there is a suspicion") does not decide the theme of the article.
    """
    m = _LIST_START.search(sentence)
    places = [("la proposition principale", sentence[: m.start()])] if m else []
    places += [("la phrase", sentence), ("le titre", section)]
    for where, text in places:
        for theme, rule, pattern in THEME_RULES:
            if hit := pattern.search(text):
                suffix = "b" if where == "le titre" else ""
                return theme, f"{rule}{suffix} : mot-clé « {hit.group(0)} » dans {where}"
    return "autre", "T0 : aucun mot-clé thématique"


def classify_impact(subject: str | None, theme: str, modality: Modality) -> tuple[str, str]:
    binding = modality in ("obligation", "interdiction")
    if subject in DIRECTLY_OBLIGED and theme in CORE_THEMES and binding:
        return "fort", "I1 : obligation contraignante, visant directement un assujetti, sur un thème d'enquête"
    if subject in DIRECTLY_OBLIGED or (theme in CORE_THEMES and binding):
        return "moyen", "I2 : vise un assujetti hors thème d'enquête, ou un thème d'enquête via une autorité"
    return "faible", "I3 : procédure, autorité ou recommandation sans effet direct sur l'enquête"


def _norm(sentence: str) -> str:
    return " ".join(_WORDS.findall(sentence.lower()))


def extract_requirements(chunks: list[Chunk], info: CorpusInfo) -> list[Requirement]:
    out: list[Requirement] = []
    seen: set[tuple[str, str]] = set()  # (doc, normalised sentence): chunks overlap
    for chunk in chunks:
        eu = chunk.doc_id in EU_DOCS
        if eu and not unit_of(chunk.chunk_id).startswith("art"):
            continue
        if not eu and chunk.doc_id not in FATF_GUIDANCE:
            continue
        for n, sent in enumerate(sentences(chunk.text), start=1):
            if not (MIN_CHARS <= len(sent) <= MAX_CHARS) or _SKIP.search(sent):
                continue
            modal = _modal(sent, eu)
            if modal is None:
                continue
            modality, pos = modal
            subject, ents, how = entities_of(sent, pos)
            if not eu and subject is None:  # FATF: only sentences whose subject is an identifiable actor
                continue
            key = (chunk.doc_id, _norm(sent))
            if key in seen:
                continue
            seen.add(key)
            theme, theme_rule = classify_theme(sent, chunk.section)
            impact, impact_rule = classify_impact(subject, theme, modality)
            impact_rule += f" — sujet : {subject or 'non identifié'} ({how})"
            out.append(
                Requirement(
                    req_id=f"{chunk.chunk_id}#s{n}",
                    doc_id=chunk.doc_id,
                    publisher=info.publisher(chunk.doc_id),
                    document=info.title(chunk.doc_id, chunk.title),
                    reference=reference_label(chunk.chunk_id),
                    section=chunk.section,
                    chunk_id=chunk.chunk_id,
                    url=info.url(chunk),
                    obligation_en=sent,
                    modality=modality,
                    subject=subject,
                    entities=ents,
                    theme=theme,
                    theme_rule=theme_rule,
                    impact=impact,
                    impact_rule=impact_rule,
                    investigation_steps=THEME_STEPS[theme],
                )
            )
    return out


def extract_deadlines(chunks: list[Chunk], info: CorpusInfo, today: date | None = None) -> list[Deadline]:
    """'shall apply from 10 July 2027' clauses of the EU acts, verbatim, with their date parsed."""
    today = today or date.today()
    out: list[Deadline] = []
    seen = set()
    for chunk in chunks:
        if chunk.doc_id not in EU_DOCS:
            continue
        for sent in sentences(chunk.text):
            for m in _APPLY_FROM.finditer(sent):
                month = _MONTHS.get(m.group(2).lower())
                if month is None:
                    continue
                d = date(int(m.group(3)), month, int(m.group(1)))
                if (chunk.doc_id, d) in seen:
                    continue
                seen.add((chunk.doc_id, d))
                # "... from 10 July 2027, except in relation to ..., to which it shall apply from 10 July 2029"
                scope = "partiel (exception)" if "except" in sent[: m.start()] else "général"
                out.append(
                    Deadline(
                        document=info.title(chunk.doc_id, chunk.title),
                        reference=reference_label(chunk.chunk_id),
                        chunk_id=chunk.chunk_id,
                        date=d.isoformat(),
                        date_fr=f"{d.day} {_MONTHS_FR[d.month - 1]} {d.year}",
                        extract=sent,
                        in_force=d <= today,
                        scope=scope,
                    )
                )
    return sorted(out, key=lambda x: x.date)
