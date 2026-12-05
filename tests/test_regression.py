"""Regression suite: replays recorded LLM answers and recomputes the published metrics.

* Agents: the 30 evaluation investigations are replayed from eval/cassettes/agent_llm.jsonl (no network)
  and their decisions (status, rule, confidence, number of arguments, cited passages, guardrail events)
  must equal eval/golden/agent_eval_golden.json. Any change in retrieval, facts or prompts makes a prompt
  miss the cassette: the test fails and says so. Re-record with ``python -m eval.agent_eval --update-golden``
  only when the change is intended.
* Retrieval and risk model: the numbers in eval/results/*.json must be reproduced exactly.

Skipped when the index, the Elliptic cache or the cassette are not available.
"""

from __future__ import annotations

import json

import numpy as np
import pytest

from src.config import PROJECT_ROOT, get_config

cfg = get_config()
EVAL = PROJECT_ROOT / "eval"
HAVE_INDEX = (cfg.paths.index_dir / "meta.json").exists()
HAVE_CACHE = (cfg.paths.elliptic_cache_dir / "meta.json").exists()
pytestmark = pytest.mark.integration


@pytest.mark.skipif(
    not (HAVE_INDEX and HAVE_CACHE and (EVAL / "golden" / "agent_eval_golden.json").exists()),
    reason="index, Elliptic cache or golden snapshot missing",
)
def test_agent_decisions_match_golden_snapshot(tmp_path):
    from eval.agent_eval import CASSETTE, snapshot
    from src.agent.investigator import Investigator
    from src.config import get_settings
    from src.llm_cache import CachingChat

    golden = json.loads((EVAL / "golden" / "agent_eval_golden.json").read_text(encoding="utf-8"))
    run_cfg = cfg.model_copy(deep=True)
    run_cfg.paths.audit_log = tmp_path / "audit.jsonl"
    llm = CachingChat(CASSETTE, mode="replay", model=get_settings().groq_model or None)
    inv = Investigator.from_config(run_cfg, llm=llm)
    diffs = {}
    for tx, expected in golden.items():
        got = snapshot(inv.investigate(int(tx)))
        if got != expected:
            diffs[tx] = {k: (expected[k], got[k]) for k in expected if expected[k] != got.get(k)}
    assert not diffs, f"decisions changed for {len(diffs)} transaction(s): {diffs}"
    assert llm.misses == 0


@pytest.mark.skipif(not HAVE_INDEX or not (EVAL / "testset.jsonl").exists(), reason="index or test set missing")
def test_retrieval_metrics_are_reproduced():
    from eval.retrieval_eval import aggregate, evaluate_mode
    from eval.testset import load_testset
    from src.rag.retriever import HybridRetriever, RetrievalMode

    published = json.loads((EVAL / "results" / "retrieval.json").read_text(encoding="utf-8"))
    items = [i for i in load_testset(EVAL / "testset.jsonl") if i.answerable and i.status == "validated"]
    retriever = HybridRetriever.from_config(cfg, with_reranker=False)
    for mode in (RetrievalMode.HYBRID, RetrievalMode.VECTOR, RetrievalMode.BM25):
        got = aggregate(evaluate_mode(retriever, items, mode)["per_item"])
        want = published["modes"][mode.value]["overall"]
        for metric in ("hit@5", "recall@5", "mrr@10"):
            assert got[metric] == pytest.approx(want[metric], abs=1e-9), (mode, metric)


@pytest.mark.skipif(not HAVE_CACHE, reason="Elliptic cache missing")
def test_risk_model_metrics_are_reproduced():
    from sklearn.metrics import average_precision_score

    from src.risk.store import LABELS_FILE, EllipticStore

    published = json.loads((EVAL / "results" / "risk_model.json").read_text(encoding="utf-8"))["segments"]
    store = EllipticStore(cfg.paths.elliptic_cache_dir)
    labels = np.load(cfg.paths.elliptic_cache_dir / LABELS_FILE)
    ts, p = store.time_step, store.scores.astype(np.float64)
    r = cfg.risk
    segments = {
        "test": (labels != -1) & (ts > r.val_end),
        "test_before_drift": (labels != -1) & (ts > r.val_end) & (ts < r.drift_time_step),
        "test_from_drift": (labels != -1) & (ts >= r.drift_time_step),
    }
    for name, m in segments.items():
        assert average_precision_score(labels[m], p[m]) == pytest.approx(published[name]["ap"], abs=1e-9), name
