"""Checks on the real Elliptic cache. Skipped when it has not been built."""

from __future__ import annotations

import numpy as np
import pytest

from src.config import get_config
from src.risk.store import META_FILE

cfg = get_config()
pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not (cfg.paths.elliptic_cache_dir / META_FILE).exists(), reason="Elliptic cache not built"),
]


@pytest.fixture(scope="module")
def scorer():
    from src.risk.scorer import RiskScorer

    return RiskScorer.from_config(cfg)


def test_cache_matches_elliptic(scorer):
    store = scorer.store
    assert len(store) == store.meta["n_transactions"] == 203_769
    assert store.n_features == 165
    assert store.meta["n_edges"] == 234_355
    assert int(store.time_step.min()) == 1 and int(store.time_step.max()) == 49


def test_real_report_is_consistent(scorer):
    store = scorer.store
    pos = int(np.argmax(store.out_degree))
    report = scorer.build_report(int(store.tx_ids[pos]))
    assert report.risk.score == pytest.approx(float(store.scores[pos]), abs=1e-4)
    assert report.graph.out_degree == int(store.out_degree.max()) and report.graph.many_destinations
    assert report.retrieval_queries and report.caveats
    assert sum(abs(c.shap) for c in report.risk.top_contributions) > 0
