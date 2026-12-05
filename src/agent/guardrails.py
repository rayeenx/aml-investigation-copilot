"""Code checks applied to every LLM argument before it can enter a report.

* citation: the chunk id was given to the agent AND exists in the corpus, and the quoted
  excerpt is a verbatim (whitespace/quote-insensitive) substring of that chunk;
* evidence: every evidence key is a known fact key;
* numbers: every number written in the statement is a value of the facts, or appears in a
  cited excerpt / the cited reference (no invented figure);
* legal references: an article number or FATF Recommendation named in the statement must be
  the article of a cited chunk or appear in a cited excerpt (no invented article).

Failures are returned as ``GuardrailEvent`` objects; the caller drops the argument
(or the offending citation / evidence key) and keeps the event for the report and audit log.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

from src.agent.corpus import CorpusInfo, article_of, reference_label
from src.agent.schemas import Fact, GuardrailEvent, LLMCitation, VerifiedCitation
from src.rag.schemas import Chunk

_DASHES = str.maketrans({c: "-" for c in "‐‑‒–—―−"})
_QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "«": '"', "»": '"', "­": None})
_ELLIPSIS = re.compile(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…)\s*")
_WS = re.compile(r"\s+")
_WORD = re.compile(r"\w+")
_BRACKETED = re.compile(r"[\[【][^\]】]{0,200}[\]】]")
_NUM = re.compile(r"(?<![\w.,])[-+−]?\d+(?:[.,]\d+)?")
_ARTICLE = re.compile(r"\b(?:articles?|art\.)\s*(\d+[a-z]?)\b", re.IGNORECASE)
_FATF_REC = re.compile(r"\b(?:recommandations?|recommendations?|R\.)\s*(\d{1,2})\b", re.IGNORECASE)
_FATF_REC_EN = re.compile(r"\b(?:Recommendations?|R\.)\s*(\d{1,2})\b")


def normalise_text(text: str) -> str:
    return _WS.sub(" ", text.translate(_DASHES).translate(_QUOTES)).strip().lower()


def canonical_chunk_id(raw: str) -> str:
    return _WS.sub("", raw.translate(_DASHES)).strip("[]【】()")


def _words(text: str) -> str:
    """Lower-case words separated by single spaces: punctuation, bullets and layout characters are ignored."""
    return " ".join(_WORD.findall(normalise_text(text)))


def extract_matches(extract: str, chunk_text: str, min_chars: int) -> bool:
    """True if ``extract`` (optionally with '...' gaps) appears word for word, in order, in ``chunk_text``.

    The comparison is on the sequence of words, so a PDF bullet or a dash that the agent
    left out does not count, but any changed, added or translated word does.
    """
    haystack = f" {_words(chunk_text)} "
    pieces = [w for w in (_words(p) for p in _ELLIPSIS.split(extract)) if w]
    if not pieces or sum(len(p) for p in pieces) < min_chars:
        return False
    pos = 0
    for piece in pieces:
        found = haystack.find(f" {piece} ", pos)
        if found < 0:
            return False
        pos = found + len(piece) + 1
    return True


def numbers_in(text: str) -> list[tuple[float, int]]:
    """Numbers written in ``text`` with their number of decimals (comma or dot as decimal separator)."""
    out = []
    for m in _NUM.finditer(text):
        raw = m.group(0).replace("−", "-").replace(",", ".")
        decimals = len(raw.split(".")[1]) if "." in raw else 0
        try:
            out.append((float(raw), decimals))
        except ValueError:
            continue
    return out


def number_is_supported(value: float, decimals: int, pool: Iterable[float]) -> bool:
    """Supported if some pool value rounds OR truncates to ``value`` at the written precision."""
    unit = 10.0 ** (-decimals)
    v = abs(value)
    for p in pool:
        a = abs(p)
        if abs(a - v) <= unit / 2 + 1e-9:  # rounded: 0.9987 written "1,00" or "1"
            return True
        if v <= a < v + unit - 1e-12:  # truncated: 99.87 written "99,8"
            return True
    return False


@dataclass
class CheckContext:
    """Everything the guardrails need for one investigation."""

    facts: dict[str, str]
    fact_numbers: list[float]
    provided: dict[str, Chunk]  # chunk id -> chunk, passages shown to the agent
    corpus: dict[str, Chunk]  # every chunk of the index
    info: CorpusInfo
    min_extract_chars: int = 20
    events: list[GuardrailEvent] = field(default_factory=list)

    def event(self, agent: str, check: str, outcome: str, detail: str) -> None:
        self.events.append(GuardrailEvent(agent=agent, check=check, outcome=outcome, detail=detail))


def verify_citation(c: LLMCitation, ctx: CheckContext, agent: str) -> VerifiedCitation | None:
    cid = canonical_chunk_id(c.chunk_id)
    if cid != c.chunk_id:
        ctx.event(agent, "citation_format", "corrige", f"identifiant normalisé : {c.chunk_id!r} -> {cid!r}")
    chunk = ctx.provided.get(cid)
    if chunk is None:
        where = "existe dans le corpus mais n'a pas été fourni à l'agent" if cid in ctx.corpus else "inexistant"
        ctx.event(agent, "citation_existe", "rejete", f"[{cid}] {where}")
        return None
    # headings are verbatim source text too (the agent sees them in the passage header)
    if not extract_matches(c.extrait, f"{chunk.section} {chunk.text}", ctx.min_extract_chars):
        ctx.event(
            agent, "citation_extrait", "rejete", f"[{cid}] extrait introuvable mot pour mot : {c.extrait[:120]!r}"
        )
        return None
    return VerifiedCitation(
        chunk_id=cid,
        doc_id=chunk.doc_id,
        publisher=ctx.info.publisher(chunk.doc_id),
        document=ctx.info.title(chunk.doc_id, chunk.title),
        reference=reference_label(cid),
        section=chunk.section,
        extract=_WS.sub(" ", c.extrait).strip(),
        url=ctx.info.url(chunk),
    )


def verify_evidence(keys: list[str], ctx: CheckContext, agent: str) -> list[Fact]:
    out: dict[str, Fact] = {}
    for raw in keys:
        key = raw.split("=")[0].split(":")[0].strip().strip("`'\"")
        if key not in ctx.facts and f"shap.{key}" in ctx.facts:
            ctx.event(agent, "element_format", "corrige", f"{raw!r} -> 'shap.{key}'")
            key = f"shap.{key}"
        if key not in ctx.facts:
            ctx.event(agent, "element_existe", "rejete", f"clé de fait inconnue : {raw!r}")
            continue
        out.setdefault(key, Fact(key=key, value=ctx.facts[key]))
    return list(out.values())


def check_statement(text: str, citations: list[VerifiedCitation], ctx: CheckContext, agent: str) -> list[str]:
    """Return the list of problems (empty = statement accepted)."""
    problems = []
    text = _BRACKETED.sub(" ", text)  # chunk ids such as [eu-amlr-2024-1624:art69:1] are not figures
    cited_text = " ".join(f"{c.extract} {c.section} {c.reference} {c.document}" for c in citations)
    pool = list(ctx.fact_numbers) + [v for v, _ in numbers_in(cited_text)]
    for value, decimals in numbers_in(text):
        if not number_is_supported(value, decimals, pool):
            problems.append(f"chiffre non justifié par les faits ni par un extrait cité : {value:g}")
    cited_articles = {article_of(c.chunk_id) for c in citations} - {None}
    cited_articles |= {a.lower() for a in _ARTICLE.findall(cited_text)}
    for art in _ARTICLE.findall(text):
        if art.lower() not in cited_articles:
            problems.append(f"article {art} cité sans passage correspondant")
    cited_recs = set(_FATF_REC_EN.findall(cited_text))
    for rec in _FATF_REC.findall(text):
        if rec not in cited_recs:
            problems.append(f"recommandation GAFI {rec} citée sans passage correspondant")
    return problems


def fatf_recommendations_in(text: str) -> list[str]:
    return sorted({f"R.{n}" for n in _FATF_REC_EN.findall(text)}, key=lambda r: int(r[2:]))
