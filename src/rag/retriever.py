"""Hybrid retriever: vector + BM25 -> RRF -> cross-encoder reranking.

``mode`` selects the pipeline so the evaluation can run the ablation with the
exact same code path:

* ``vector``        - FAISS only
* ``bm25``          - BM25 only
* ``hybrid``        - RRF fusion of both
* ``hybrid_rerank`` - RRF fusion, then cross-encoder on the top ``rerank_top_n``

Callers that do not pass ``mode`` get ``retrieval.default_mode`` from the config.
"""

from __future__ import annotations

import logging
from enum import StrEnum
from typing import Protocol

import numpy as np

from src.config import AppConfig, RetrievalConfig
from src.rag.bm25 import BM25Index
from src.rag.chunking import index_text
from src.rag.fusion import reciprocal_rank_fusion
from src.rag.index import VectorIndex
from src.rag.schemas import Chunk, RetrievedPassage

logger = logging.getLogger(__name__)


class RetrievalMode(StrEnum):
    VECTOR = "vector"
    BM25 = "bm25"
    HYBRID = "hybrid"
    HYBRID_RERANK = "hybrid_rerank"


class QueryEncoder(Protocol):
    def encode_query(self, query: str) -> np.ndarray: ...


class Reranker(Protocol):
    def score(self, query: str, passages: list[str]) -> np.ndarray: ...


class HybridRetriever:
    def __init__(
        self,
        vector_index: VectorIndex,
        encoder: QueryEncoder,
        reranker: Reranker | None,
        cfg: RetrievalConfig,
    ) -> None:
        self.vector_index = vector_index
        self.encoder = encoder
        self.reranker = reranker
        self.cfg = cfg
        self.chunks: dict[str, Chunk] = vector_index.by_id
        ids = [c.chunk_id for c in vector_index.chunks]
        self.bm25 = BM25Index(ids, [index_text(c) for c in vector_index.chunks])

    @classmethod
    def from_config(cls, cfg: AppConfig, with_reranker: bool | None = None) -> HybridRetriever:
        """``with_reranker=None`` loads the cross-encoder only if the default mode needs it."""
        from src.rag.embeddings import Embedder
        from src.rag.reranker import CrossEncoderReranker

        vindex = VectorIndex.load(cfg.paths.index_dir, expected_model=cfg.embeddings.model_name)
        if with_reranker is None:
            with_reranker = cfg.retrieval.default_mode == RetrievalMode.HYBRID_RERANK
        reranker = CrossEncoderReranker(cfg.reranker) if with_reranker else None
        return cls(vindex, Embedder(cfg.embeddings), reranker, cfg.retrieval)

    def get_chunk(self, chunk_id: str) -> Chunk | None:
        return self.chunks.get(chunk_id)

    def search(
        self,
        query: str,
        top_k: int | None = None,
        mode: RetrievalMode | str | None = None,
    ) -> list[RetrievedPassage]:
        mode = RetrievalMode(mode or self.cfg.default_mode)
        top_k = top_k or self.cfg.final_top_k
        if not query.strip():
            return []

        vector_hits: list[tuple[str, float]] = []
        bm25_hits: list[tuple[str, float]] = []
        if mode != RetrievalMode.BM25:
            vector_hits = self.vector_index.search(self.encoder.encode_query(query), self.cfg.vector_top_k)
        if mode != RetrievalMode.VECTOR:
            bm25_hits = self.bm25.search(query, self.cfg.bm25_top_k)

        vector_rank = {cid: r for r, (cid, _) in enumerate(vector_hits, start=1)}
        bm25_rank = {cid: r for r, (cid, _) in enumerate(bm25_hits, start=1)}

        if mode == RetrievalMode.VECTOR:
            ranked = vector_hits
        elif mode == RetrievalMode.BM25:
            ranked = bm25_hits
        else:
            ranked = reciprocal_rank_fusion([[c for c, _ in vector_hits], [c for c, _ in bm25_hits]], k=self.cfg.rrf_k)
        rrf_scores = dict(ranked) if mode in (RetrievalMode.HYBRID, RetrievalMode.HYBRID_RERANK) else {}

        rerank_scores: dict[str, float] = {}
        if mode == RetrievalMode.HYBRID_RERANK:
            if self.reranker is None:
                raise RuntimeError("hybrid_rerank mode requires a reranker")
            candidates = [cid for cid, _ in ranked[: self.cfg.rerank_top_n]]
            scores = self.reranker.score(query, [index_text(self.chunks[c]) for c in candidates])
            rerank_scores = {c: float(s) for c, s in zip(candidates, scores, strict=True)}
            ranked = sorted(rerank_scores.items(), key=lambda kv: kv[1], reverse=True)

        results = []
        for cid, score in ranked[:top_k]:
            chunk = self.chunks[cid]
            results.append(
                RetrievedPassage(
                    chunk_id=cid,
                    doc_id=chunk.doc_id,
                    title=chunk.title,
                    section=chunk.section,
                    page=chunk.page,
                    text=chunk.text,
                    score=score,
                    rerank_score=rerank_scores.get(cid),
                    rrf_score=rrf_scores.get(cid),
                    vector_rank=vector_rank.get(cid),
                    bm25_rank=bm25_rank.get(cid),
                )
            )
        logger.debug("search(%r, mode=%s) -> %s", query, mode, [r.chunk_id for r in results])
        return results
