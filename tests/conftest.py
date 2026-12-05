from __future__ import annotations

import hashlib
import re

import numpy as np
import pytest

from src.config import AgentConfig, ChunkingConfig, RecommendationConfig, RetrievalConfig, RiskConfig, load_config
from src.rag.chunking import index_text
from src.rag.index import VectorIndex
from src.rag.retriever import HybridRetriever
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


# ---------------------------------------------------------------- agents / API (phases 4-6)
@pytest.fixture
def app_cfg():
    cfg = load_config()
    cfg.agent = AgentConfig(
        passages_per_query=1,
        max_passages=3,
        min_passages=1,
        legal_queries=["large cash deposits immediate wire transfers abroad"],
        legal_passages_per_query=1,
        red_team_queries=["mixing tumbling services obscure flow"],
        red_team_passages_per_query=1,
        min_extract_chars=20,
        max_attempts=2,
    )
    cfg.recommendation = RecommendationConfig()
    cfg.risk = RiskConfig()
    return cfg


@pytest.fixture
def retriever(vector_index, retrieval_cfg):
    return HybridRetriever(vector_index, FakeEncoder(), OverlapReranker(), retrieval_cfg)


@pytest.fixture
def client(app_cfg, retriever, tmp_path):
    """FastAPI TestClient wired to fake services (imports are lazy: the api extra is optional)."""
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    from src.api.app import Services, app, get_services

    app_cfg = app_cfg.model_copy(deep=True)
    app_cfg.paths.audit_log = tmp_path / "audit.jsonl"
    app_cfg.paths.regwatch_dir = tmp_path / "regwatch"
    from tests.test_agent import (
        GOOD_PROSECUTION,
        GOOD_RED_TEAM,
        FakeScorer,
        ScriptedLLM,
        make_investigator,
        make_risk_report,
    )

    svc = Services(app_cfg)
    inv = make_investigator(app_cfg, retriever, tmp_path, ScriptedLLM(GOOD_PROSECUTION, GOOD_RED_TEAM))
    svc.__dict__["investigator"] = inv  # cached_property override
    svc.__dict__["scorer"] = FakeScorer(make_risk_report())
    svc.ground_truth = lambda tx: "licite"
    app.dependency_overrides[get_services] = lambda: svc
    yield TestClient(app), svc
    app.dependency_overrides.clear()
