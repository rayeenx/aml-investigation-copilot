"""Reciprocal Rank Fusion (Cormack et al., 2009).

RRF only uses ranks, so the cosine scores of the vector index and the unbounded
BM25 scores never need to be normalised against each other.
"""

from __future__ import annotations

from collections.abc import Sequence


def reciprocal_rank_fusion(rankings: Sequence[Sequence[str]], k: int = 60) -> list[tuple[str, float]]:
    """Fuse ranked id lists. ``score(d) = sum_r 1 / (k + rank_r(d))`` with 1-based ranks.

    Ties are broken by first appearance, which keeps the output deterministic.
    """
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
