"""Checks on the real index. Skipped when the index has not been built."""

from __future__ import annotations

import pytest

from src.config import get_config

cfg = get_config()
pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not (cfg.paths.index_dir / "meta.json").exists(), reason="index not built"),
]


@pytest.fixture(scope="module")
def retriever():
    from src.rag.retriever import HybridRetriever

    return HybridRetriever.from_config(cfg)


def test_index_consistency(retriever):
    chunks = retriever.vector_index.chunks
    assert len({c.chunk_id for c in chunks}) == len(chunks)
    assert all(c.text.strip() for c in chunks)
    assert max(c.n_tokens for c in chunks) <= cfg.chunking.max_tokens + cfg.chunking.min_tokens


def test_real_query_returns_cited_passages(retriever):
    results = retriever.search("customer due diligence measures for crypto-asset transfers")
    assert results
    for r in results:
        assert retriever.get_chunk(r.chunk_id).text == r.text
        assert 0.0 <= r.score <= 1.0
