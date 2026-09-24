"""Data models shared by parsing, chunking, indexing and retrieval."""

from __future__ import annotations

from pydantic import BaseModel, Field


class SourceDocument(BaseModel):
    """One entry of ``scripts/sources.yaml``."""

    doc_id: str
    title: str
    publisher: str
    format: str  # "pdf" | "html"
    url: str
    landing_page: str | None = None
    celex: str | None = None


class Block(BaseModel):
    """A structural unit extracted by the parser (a paragraph, an article, a recital...).

    ``unit`` is a short citable locator used to build chunk ids, e.g. ``art18``,
    ``rct12`` or ``p7`` (PDF page).
    """

    doc_id: str
    section: str
    unit: str
    text: str
    page: int | None = None


class Chunk(BaseModel):
    chunk_id: str
    doc_id: str
    title: str
    section: str
    page: int | None = None
    page_end: int | None = None
    text: str
    n_tokens: int
    source_url: str | None = None


class RetrievedPassage(BaseModel):
    """A retrieval result: exact passage text plus its citable id and scores."""

    chunk_id: str
    doc_id: str
    title: str
    section: str
    page: int | None = None
    text: str
    score: float = Field(description="Score of the last stage that ranked this passage")
    rerank_score: float | None = None
    rrf_score: float | None = None
    vector_rank: int | None = None
    bm25_rank: int | None = None

    def citation_label(self) -> str:
        loc = f"p. {self.page}" if self.page is not None else self.section
        return f"[{self.chunk_id}] {self.title} - {loc}"
