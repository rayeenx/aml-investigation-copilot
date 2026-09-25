"""Minimal cited RAG answer (phase 1).

Retrieve passages, ask the LLM to answer using only those passages with
``[chunk_id]`` citations, then check that every cited id was actually
retrieved. The full guard-railed investigation agent comes in phase 4.
"""

from __future__ import annotations

import re

from pydantic import BaseModel

from src.llm import ChatClient
from src.rag.retriever import HybridRetriever
from src.rag.schemas import RetrievedPassage

# chunk ids look like "eu-amlr-2024-1624:art20:1" or "fatf-va-redflags-2020:p12:3"
CHUNK_ID = re.compile(r"[a-z0-9][a-z0-9\-]*:[A-Za-z0-9]+:\d+")
CITATION = re.compile(rf"\[({CHUNK_ID.pattern})\]")
# Anything in brackets that contains a colon: a citation attempt, well-formed or not
CITATION_LIKE = re.compile(r"\[([^\[\]\n]{1,300}:[^\[\]\n]{1,300})\]")
# LLMs sometimes emit typographic hyphens (U+2010..U+2015, U+2212) inside ids
_DASHES = str.maketrans({c: "-" for c in "‐‑‒–—―−"})
_GROUP_SEP = re.compile(r"[;,]")
# Bracket variants seen in LLM output (gpt-oss natively cites with 【...】)
_BRACKETS = str.maketrans({"【": "[", "】": "]", "［": "[", "］": "]", "〔": "[", "〕": "]", "⟦": "[", "⟧": "]"})

SYSTEM_PROMPT = """You answer questions about anti-money-laundering typologies and EU AML law.
Rules:
- Use ONLY the passages provided. Do not use outside knowledge.
- After every sentence that states a fact, cite the supporting passage id in square brackets, e.g. [doc:unit:1].
- Only cite ids that appear in the passages, copied character for character (plain ASCII hyphens).
- If the passages do not answer the question, reply exactly: INSUFFICIENT_SOURCES"""


class CitedAnswer(BaseModel):
    question: str
    answer: str
    cited_ids: list[str]
    invalid_citations: list[str]  # well-formed ids that were not retrieved, plus malformed citation attempts
    passages: list[RetrievedPassage]
    insufficient: bool

    @property
    def uncited(self) -> bool:
        """A substantive answer without a single recognised citation: must be treated as a failure."""
        return not self.insufficient and not self.cited_ids


def normalize_citations(text: str) -> str:
    """Canonicalise bracketed citations so they can be checked and rendered as links.

    * typographic dashes -> ASCII hyphen, whitespace removed: ``[eu‑tfr : art14 : 3]`` -> ``[eu-tfr:art14:3]``
    * grouped citations are split: ``[id1; id2]`` -> ``[id1][id2]``
    * bracket variants become square brackets: ``【id】`` -> ``[id]``

    A bracket whose parts are not all valid ids is left (normalised) as one
    bracket, so ``malformed_citations`` reports it.
    """

    def fix(m: re.Match[str]) -> str:
        inner = re.sub(r"\s+", "", m.group(1).translate(_DASHES))
        parts = [p for p in _GROUP_SEP.split(inner) if p]
        if parts and all(CHUNK_ID.fullmatch(p) for p in parts):
            return "".join(f"[{p}]" for p in parts)
        return f"[{inner}]"

    return CITATION_LIKE.sub(fix, text.translate(_BRACKETS))


def extract_citations(text: str) -> list[str]:
    seen: dict[str, None] = {}
    for m in CITATION.finditer(normalize_citations(text)):
        seen.setdefault(m.group(1), None)
    return list(seen)


def malformed_citations(text: str) -> list[str]:
    """Bracketed citation attempts that do not match the chunk-id format even after normalisation."""
    return [m.group(0) for m in CITATION_LIKE.finditer(normalize_citations(text)) if not CITATION.fullmatch(m.group(0))]


def format_passages(passages: list[RetrievedPassage]) -> str:
    return "\n\n".join(f"[{p.chunk_id}] ({p.title} - {p.section})\n{p.text}" for p in passages)


def answer_question(
    question: str, retriever: HybridRetriever, llm: ChatClient, top_k: int | None = None
) -> CitedAnswer:
    passages = retriever.search(question, top_k=top_k)
    if not passages:
        return CitedAnswer(
            question=question,
            answer="INSUFFICIENT_SOURCES",
            cited_ids=[],
            invalid_citations=[],
            passages=[],
            insufficient=True,
        )
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Passages:\n\n{format_passages(passages)}\n\nQuestion: {question}"},
    ]
    text = normalize_citations(llm.complete(messages).strip())
    cited = extract_citations(text)
    retrieved_ids = {p.chunk_id for p in passages}
    return CitedAnswer(
        question=question,
        answer=text,
        cited_ids=cited,
        invalid_citations=[c for c in cited if c not in retrieved_ids] + malformed_citations(text),
        passages=passages,
        insufficient=text.startswith("INSUFFICIENT_SOURCES"),
    )
