from __future__ import annotations

import hashlib
import re

import numpy as np
import pytest

from src.config import ChunkingConfig, RetrievalConfig
from src.rag.chunking import index_text
from src.rag.index import VectorIndex
from src.rag.schemas import Chunk, SourceDocument

_WORD = re.compile(r"[a-z]+")
DIM = 256


def bow_vector(text: str) -> np.ndarray:
    """Deterministic hashed bag-of-words embedding, L2-normalised (test stand-in for a real model)."""
    vec = np.zeros(DIM, dtype=np.float32)
    for w in _WORD.findall(text.lower()):
        vec[int(hashlib.md5(w.encode()).hexdigest(), 16) % DIM] += 1.0
    norm = np.linalg.norm(vec)
    return vec / norm if norm else vec


class FakeEncoder:
    def encode_query(self, query: str) -> np.ndarray:
        return bow_vector(query)


class OverlapReranker:
    """Scores passages by the fraction of query words they contain."""

    def score(self, query: str, passages: list[str]) -> np.ndarray:
        q = set(_WORD.findall(query.lower()))
        return np.array([len(q & set(_WORD.findall(p.lower()))) / max(len(q), 1) for p in passages], dtype=np.float32)


@pytest.fixture
def source() -> SourceDocument:
    return SourceDocument(doc_id="test-doc", title="Test document", publisher="test", format="html", url="http://x")


@pytest.fixture
def chunking_cfg() -> ChunkingConfig:
    return ChunkingConfig(max_tokens=40, overlap_tokens=10, min_tokens=5)


@pytest.fixture
def corpus() -> list[Chunk]:
    texts = {
        "d:art1:1": ("Article 1 - Mixers", "Use of mixing or tumbling services to obscure the flow of virtual assets."),
        "d:art2:1": (
            "Article 2 - Structuring",
            "Transactions structured below reporting thresholds in many small amounts.",
        ),
        "d:art3:1": ("Article 3 - Peeling", "A peeling chain moves funds through a long sequence of new addresses."),
        "d:art4:1": ("Article 4 - Fan-in", "Funds from many sources are aggregated into a single wallet address."),
        "d:art5:1": ("Article 5 - Cash", "Large cash deposits followed by immediate wire transfers abroad."),
    }
    return [
        Chunk(chunk_id=cid, doc_id="d", title="Doc", section=sec, text=txt, n_tokens=len(txt.split()))
        for cid, (sec, txt) in texts.items()
    ]


@pytest.fixture
def vector_index(corpus: list[Chunk]) -> VectorIndex:
    emb = np.stack([bow_vector(index_text(c)) for c in corpus])
    return VectorIndex.build(corpus, emb, {"embedding_model": "fake"})


@pytest.fixture
def retrieval_cfg() -> RetrievalConfig:
    return RetrievalConfig(vector_top_k=5, bm25_top_k=5, rrf_k=60, rerank_top_n=5, final_top_k=3)
