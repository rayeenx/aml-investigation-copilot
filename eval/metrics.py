"""Retrieval metrics. ``ranked`` is the list of retrieved chunk ids, best first."""

from __future__ import annotations

from collections.abc import Sequence


def recall_at_k(ranked: Sequence[str], relevant: set[str], k: int) -> float:
    """Share of the relevant passages found in the top ``k``."""
    if not relevant:
        raise ValueError("recall is undefined without relevant passages")
    return len(relevant.intersection(ranked[:k])) / len(relevant)


def hit_at_k(ranked: Sequence[str], relevant: set[str], k: int) -> float:
    """1 if at least one relevant passage is in the top ``k`` (what a cited answer needs), else 0."""
    return 1.0 if relevant.intersection(ranked[:k]) else 0.0


def reciprocal_rank(ranked: Sequence[str], relevant: set[str], k: int | None = None) -> float:
    """1 / rank of the first relevant passage within the top ``k`` (0 if none)."""
    for rank, cid in enumerate(ranked[:k] if k else ranked, start=1):
        if cid in relevant:
            return 1.0 / rank
    return 0.0


def mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0
