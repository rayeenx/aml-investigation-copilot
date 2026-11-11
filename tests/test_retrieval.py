from __future__ import annotations

import numpy as np
import pytest

from src.rag.bm25 import BM25Index, tokenize
from src.rag.fusion import reciprocal_rank_fusion
from src.rag.index import VectorIndex
from src.rag.retriever import HybridRetriever, RetrievalMode
from tests.conftest import FakeEncoder, OverlapReranker


def test_rrf_scores_and_order():
    fused = reciprocal_rank_fusion([["a", "b", "c"], ["b", "c", "d"]], k=60)
    scores = dict(fused)
    assert scores["b"] == pytest.approx(1 / 62 + 1 / 61)
    assert scores["a"] == pytest.approx(1 / 61)
    assert scores["d"] == pytest.approx(1 / 63)
    assert [d for d, _ in fused][:2] == ["b", "c"]


def test_rrf_empty():
    assert reciprocal_rank_fusion([[], []]) == []


def test_bm25_tokenizer_and_search():
    assert tokenize("The use of Mixers, and tumbling-services!") == ["use", "mixers", "tumbling-services"]
    idx = BM25Index(["x", "y", "z"], ["mixing services obscure flows", "cash deposit", "wire transfer abroad"])
    hits = idx.search("mixing services", top_k=2)
    assert hits[0][0] == "x"
    assert idx.search("the of", top_k=2) == []  # only stop words


def test_vector_index_roundtrip(tmp_path, vector_index):
    vector_index.save(tmp_path)
    loaded = VectorIndex.load(tmp_path, expected_model="fake")
    assert [c.chunk_id for c in loaded.chunks] == [c.chunk_id for c in vector_index.chunks]
    q = np.ones(loaded.index.d, dtype=np.float32)
    assert loaded.search(q, 3) == vector_index.search(q, 3)
    with pytest.raises(ValueError, match="rebuild"):
        VectorIndex.load(tmp_path, expected_model="another-model")


@pytest.fixture
def retriever(vector_index, retrieval_cfg):
    return HybridRetriever(vector_index, FakeEncoder(), OverlapReranker(), retrieval_cfg)


@pytest.mark.parametrize("mode", list(RetrievalMode))
def test_every_mode_finds_relevant_passage(retriever, mode):
    results = retriever.search("peeling chain through new addresses", mode=mode)
    assert results[0].chunk_id == "d:art3:1"


def test_results_carry_exact_text_and_citable_ids(retriever, corpus):
    by_id = {c.chunk_id: c for c in corpus}
    results = retriever.search("mixing tumbling services", mode="hybrid_rerank")
    assert len(results) == 3
    for r in results:
        assert r.text == by_id[r.chunk_id].text
        assert r.rerank_score is not None and r.rrf_score is not None
        assert r.citation_label().startswith(f"[{r.chunk_id}]")
    assert [r.score for r in results] == sorted((r.score for r in results), reverse=True)


def test_scores_filled_per_mode(retriever):
    vec = retriever.search("cash deposits", mode="vector")[0]
    assert vec.rrf_score is None and vec.rerank_score is None and vec.vector_rank == 1
    hyb = retriever.search("cash deposits", mode="hybrid")[0]
    assert hyb.rrf_score is not None and hyb.rerank_score is None


def test_reranker_can_reorder(vector_index, retrieval_cfg):
    class Reverse:
        def score(self, query, passages):
            return np.arange(len(passages), dtype=np.float32)  # last candidate gets the best score

    r = HybridRetriever(vector_index, FakeEncoder(), Reverse(), retrieval_cfg)
    hybrid = r.search("cash deposits", mode="hybrid", top_k=5)
    reranked = r.search("cash deposits", mode="hybrid_rerank", top_k=5)
    assert reranked[0].chunk_id == hybrid[-1].chunk_id


def test_empty_query_and_missing_reranker(vector_index, retrieval_cfg):
    r = HybridRetriever(vector_index, FakeEncoder(), None, retrieval_cfg)
    assert r.search("   ") == []
    with pytest.raises(RuntimeError):
        r.search("cash", mode="hybrid_rerank")


def test_default_mode_comes_from_config(vector_index, retrieval_cfg):
    reranker = OverlapReranker()
    hybrid_cfg = retrieval_cfg.model_copy(update={"default_mode": "hybrid"})
    r = HybridRetriever(vector_index, FakeEncoder(), reranker, hybrid_cfg)
    assert r.search("cash deposits")[0].rerank_score is None
    rerank_cfg = retrieval_cfg.model_copy(update={"default_mode": "hybrid_rerank"})
    r = HybridRetriever(vector_index, FakeEncoder(), reranker, rerank_cfg)
    assert r.search("cash deposits")[0].rerank_score is not None
