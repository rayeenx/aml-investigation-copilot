"""Lexical retrieval with BM25 (rank-bm25).

The index is rebuilt from ``chunks.jsonl`` at load time: it takes well under a
second for a few thousand chunks, which avoids pickling a third-party object.
"""

from __future__ import annotations

import re

import numpy as np
from rank_bm25 import BM25Okapi

_TOKEN = re.compile(r"[a-z0-9]+(?:[-'][a-z0-9]+)*")

# Short English stop-word list: enough to stop "the/of/and" dominating, while
# keeping legally meaningful words ("shall", "not", "any").
STOPWORDS = frozenset(
    """a an and are as at be by for from has have in into is it its of on or that the their them
    there these this those to was were which with""".split()
)


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in STOPWORDS]


class BM25Index:
    def __init__(self, ids: list[str], texts: list[str]) -> None:
        if len(ids) != len(texts):
            raise ValueError("ids and texts must have the same length")
        self.ids = ids
        self._bm25 = BM25Okapi([tokenize(t) for t in texts])

    def search(self, query: str, top_k: int) -> list[tuple[str, float]]:
        tokens = tokenize(query)
        if not tokens:
            return []
        scores = self._bm25.get_scores(tokens)
        order = np.argsort(-scores)[:top_k]
        return [(self.ids[i], float(scores[i])) for i in order if scores[i] > 0]
