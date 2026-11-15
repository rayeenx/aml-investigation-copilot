"""Unit tests of the risk package on a small synthetic Elliptic-like dataset.

The fixture writes raw CSVs in the Kaggle layout, trains a tiny LightGBM model on
them, builds the cache with ``build_cache`` and loads it through the real store, so
the whole pipeline is exercised without the 690 MB dataset.
"""

from __future__ import annotations

import json

import joblib
import lightgbm as lgb
import numpy as np
import pandas as pd
import pytest

from src.config import RiskConfig
from src.risk.descriptors import CAVEATS, QUERIES, chain_length
from src.risk.model import RiskModel
from src.risk.prepare import CLASSES_CSV, EDGES_CSV, FEATURES_CSV, build_cache, csr
from src.risk.schemas import RiskReport
from src.risk.scorer import RiskScorer
from src.risk.store import LABELS_FILE, MODEL_FILE, EllipticStore

N_FEATURES = 6
CFG = RiskConfig(train_end=30, val_end=34, drift_time_step=43, n_local_features=4, top_contributions=3)

# graph roles (positions in the features file)
HUB_OUT, HUB_IN, CHAIN, ISOLATED = 0, 1, [2, 3, 4, 5], 6
TX_OF = lambda pos: 1000 + pos  # noqa: E731


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory):
    rng = np.random.default_rng(0)
    n = 160
    ts = np.concatenate([np.full(100, 10), np.full(20, 32), np.full(30, 40), np.full(10, 45)])
    X = rng.normal(size=(n, N_FEATURES))
    # illicit when feature 0 is high; 30% of rows unlabelled
    label = (X[:, 0] > 0.6).astype(int)
    label[rng.random(n) < 0.3] = -1
    label[HUB_OUT] = -1
    tx = np.array([TX_OF(i) for i in range(n)])

    raw = tmp_path_factory.mktemp("elliptic")
    pd.DataFrame(np.column_stack([tx, ts, X])).to_csv(raw / FEATURES_CSV, header=False, index=False)
    cls = pd.DataFrame({"txId": tx, "class": ["unknown" if y == -1 else ("1" if y == 1 else "2") for y in label]})
    cls.to_csv(raw / CLASSES_CSV, index=False)

    edges = [(TX_OF(HUB_OUT), TX_OF(k)) for k in range(20, 32)]  # 12 destinations
    edges += [(TX_OF(k), TX_OF(HUB_IN)) for k in range(40, 50)]  # 10 sources
    edges += [(TX_OF(a), TX_OF(b)) for a, b in zip(CHAIN, CHAIN[1:], strict=False)]  # chain 2->3->4->5
    edges += [(TX_OF(60), TX_OF(CHAIN[0])), (TX_OF(CHAIN[-1]), TX_OF(61))]  # chain ends feed/are fed by hubs' peers
    edges += [(TX_OF(62), TX_OF(60)), (TX_OF(63), TX_OF(60))]  # tx 60 has 2 inputs -> not a hop
    pd.DataFrame(edges, columns=["txId1", "txId2"]).to_csv(raw / EDGES_CSV, index=False)

    train = (ts <= 30) & (label != -1)
    mean, std = X[train].mean(0), X[train].std(0)
    model = lgb.LGBMClassifier(n_estimators=20, num_leaves=4, min_child_samples=2, min_data_in_bin=1, verbose=-1)
    model.fit((X[train] - mean) / std, label[train])
    model_path = raw / "model.pkl"
    joblib.dump(model, model_path)

    cache = tmp_path_factory.mktemp("cache")
    meta = build_cache(raw, model_path, cache, CFG)
    return {"raw": raw, "cache": cache, "meta": meta, "ts": ts, "label": label, "n": n}


@pytest.fixture(scope="module")
def store(synthetic) -> EllipticStore:
    return EllipticStore(synthetic["cache"])


@pytest.fixture(scope="module")
def scorer(synthetic, store) -> RiskScorer:
    return RiskScorer(store, RiskModel.from_file(synthetic["cache"] / MODEL_FILE), CFG)


def test_csr_groups_neighbours():
    ptr, idx = csr(np.array([2, 0, 2, 1]), np.array([5, 6, 7, 8]), n=3)
    assert ptr.tolist() == [0, 1, 2, 4]
    assert sorted(idx[ptr[2] : ptr[3]].tolist()) == [5, 7]


def test_cache_meta_and_arrays(synthetic, store):
    meta = synthetic["meta"]
    assert meta["n_transactions"] == synthetic["n"] == len(store)
    assert meta["n_features"] == N_FEATURES == store.n_features
    assert meta["n_edges"] == 12 + 10 + 3 + 2 + 2 and meta["n_edges_dropped"] == 0
    assert meta["split"]["n_unlabelled"] == int((synthetic["label"] == -1).sum())
    assert json.loads((synthetic["cache"] / "meta.json").read_text(encoding="utf-8")) == meta
    assert store.in_degree.sum() == store.out_degree.sum() == meta["n_edges"]
    assert store.feature_quantiles.shape == (N_FEATURES, 101)
    # standardisation is train-only: training rows have mean ~0 and std ~1
    train_rows = (synthetic["ts"] <= 30) & (synthetic["label"] != -1)
    X_train = np.asarray(store.X[np.flatnonzero(train_rows)])
    assert np.allclose(X_train.mean(0), 0, atol=1e-5) and np.allclose(X_train.std(0), 1, atol=1e-4)


def test_store_never_loads_labels(synthetic, store):
    assert (synthetic["cache"] / LABELS_FILE).exists()  # available to the eval script...
    assert not any("label" in attr for attr in vars(store))  # ...but not through the store


def test_lookup_and_unknown_id(store):
    assert store.position(TX_OF(5)) == 5
    with pytest.raises(KeyError):
        store.position(999999)
    assert store.score_percentile(-1.0) == 0.0 and store.score_percentile(2.0) == 100.0
    assert 0 <= store.feature_percentile(0, 0.0) <= 100


def test_explain_invariant(scorer, store):
    X = np.asarray(store.X[:7])
    shap_values, base = scorer.model.explain(X)
    assert shap_values.shape == (7, N_FEATURES)
    assert np.allclose(base + shap_values.sum(axis=1), scorer.model.predict_raw(X), atol=1e-5)


def test_get_risk_score_is_consistent_with_cache(scorer, store, synthetic):
    for pos in (HUB_OUT, CHAIN[1], ISOLATED, 150):
        r = scorer.get_risk_score(TX_OF(pos))
        assert 0.0 <= r.score <= 1.0
        assert r.score == pytest.approx(float(store.scores[pos]), abs=1e-5)
        assert 0.0 <= r.score_percentile_train <= 100.0
        assert r.time_step == int(synthetic["ts"][pos])
        assert len(r.top_contributions) == CFG.top_contributions
        assert r.local_share + r.neighbourhood_share == pytest.approx(1.0)
        assert all(0 <= c.percentile_train <= 100 for c in r.top_contributions)
        groups = {c.feature: c.group for c in r.top_contributions}
        assert all((g == "local") == (int(f[1:]) < CFG.n_local_features) for f, g in groups.items())


def test_period_and_drift_flags(scorer):
    assert scorer.get_risk_score(TX_OF(0)).period == "train"
    r_val = scorer.get_risk_score(TX_OF(105))
    assert r_val.period == "validation" and not r_val.after_drift
    r_post = scorer.get_risk_score(TX_OF(155))
    assert r_post.period == "test" and r_post.after_drift


def test_graph_descriptors_patterns(scorer, store):
    hub_out = scorer.get_graph_descriptors(TX_OF(HUB_OUT))
    assert hub_out.out_degree == 12 and hub_out.many_destinations and not hub_out.many_sources
    hub_in = scorer.get_graph_descriptors(TX_OF(HUB_IN))
    assert hub_in.in_degree == 10 and hub_in.many_sources and hub_in.n_counterparties == 10
    mid = scorer.get_graph_descriptors(TX_OF(CHAIN[1]))
    assert mid.pass_through and mid.chain_length == len(CHAIN)
    assert chain_length(store, 60) == 0  # two inputs: not a hop
    iso = scorer.get_graph_descriptors(TX_OF(ISOLATED))
    assert iso.n_counterparties == 0 and iso.max_counterparty_score is None and not iso.pass_through
    # high-risk counting matches a manual computation
    neigh = np.unique(np.concatenate([store.predecessors(HUB_OUT), store.successors(HUB_OUT)]))
    assert hub_out.n_high_risk_counterparties == int((store.scores[neigh] > hub_out.high_risk_threshold).sum())


def test_report_statements_and_queries(scorer):
    rep = scorer.build_report(TX_OF(HUB_OUT))
    assert isinstance(rep, RiskReport)
    patterns = [b.pattern for b in rep.behaviour]
    assert patterns[0] == "many_destinations" and "model_context" in patterns and "concept_drift" not in patterns
    assert "12 transactions destinataires" in rep.behaviour[0].statement_fr
    assert rep.retrieval_queries == [QUERIES["many_destinations"]] + [QUERIES[p] for p in patterns[1:] if p in QUERIES]
    assert rep.caveats == CAVEATS and len(rep.caveats) >= 3
    assert all(b.evidence for b in rep.behaviour)

    chain = scorer.build_report(TX_OF(CHAIN[1]))
    assert any(b.pattern == "pass_through" and "chaîne de 4" in b.statement_fr for b in chain.behaviour)

    iso = scorer.build_report(TX_OF(ISOLATED))
    assert [b.pattern for b in iso.behaviour][0] == "no_graph_pattern"
    assert iso.retrieval_queries == [] or all(q in QUERIES.values() for q in iso.retrieval_queries)

    post = scorer.build_report(TX_OF(155))
    assert [b.pattern for b in post.behaviour][-1] == "concept_drift"
    json.loads(post.model_dump_json())  # serialisable for the API


def test_scorer_rejects_feature_mismatch(store):
    class ThreeFeatureModel:
        n_features = 3

    with pytest.raises(ValueError, match="features"):
        RiskScorer(store, ThreeFeatureModel(), CFG)
