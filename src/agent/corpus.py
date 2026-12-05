"""Corpus metadata for citations: human-readable reference, publisher and link of a chunk."""

from __future__ import annotations

import re

from src.rag.schemas import Chunk, SourceDocument

_UNIT = re.compile(r"^(art|anx|rct|p)(.+)$")


def unit_of(chunk_id: str) -> str:
    parts = chunk_id.split(":")
    return parts[1] if len(parts) >= 3 else ""


def reference_label(chunk_id: str) -> str:
    """``eu-amlr-2024-1624:art69:2`` -> 'Article 69'; ``...:anxIII:1`` -> 'Annexe III'; ``...:p7:4`` -> 'p. 7'."""
    m = _UNIT.match(unit_of(chunk_id))
    if not m:
        return unit_of(chunk_id)
    kind, rest = m.groups()
    return {"art": f"Article {rest}", "anx": f"Annexe {rest}", "rct": f"Considérant {rest}", "p": f"p. {rest}"}[kind]


def article_of(chunk_id: str) -> str | None:
    """Article number ('69', '19a') when the chunk is an article, else None."""
    m = _UNIT.match(unit_of(chunk_id))
    return m.group(2).lower() if m and m.group(1) == "art" else None


class CorpusInfo:
    """Look-up of source documents (``scripts/sources.yaml``) for chunk ids."""

    def __init__(self, sources: list[SourceDocument]) -> None:
        self.sources = {s.doc_id: s for s in sources}

    def publisher(self, doc_id: str) -> str:
        s = self.sources.get(doc_id)
        return s.publisher if s else doc_id

    def title(self, doc_id: str, fallback: str = "") -> str:
        s = self.sources.get(doc_id)
        return s.title if s else (fallback or doc_id)

    def url(self, chunk: Chunk) -> str | None:
        """FATF PDFs: direct link to the page (#page=N). EUR-Lex: the CELEX page of the act."""
        s = self.sources.get(chunk.doc_id)
        if s is None:
            return chunk.source_url
        if s.format == "pdf":
            return f"{s.url}#page={chunk.page}" if chunk.page else s.url
        return s.landing_page or s.url
