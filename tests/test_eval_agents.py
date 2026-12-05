"""Phase 5 helpers: LLM record/replay cache, agreement statistics, aggregation of the agent evaluation."""

from __future__ import annotations

import pytest

from eval.agent_eval import aggregate
from eval.faithfulness import cohen_kappa, render
from src.llm_cache import CacheMiss, CachingChat, call_key


class CountingLLM:
    model = "m"

    def __init__(self):
        self.calls = 0
        self.last_call = {"usage": {"total_tokens": 10}}

    def complete(self, messages, *, json_mode=False):
        self.calls += 1
        return f"answer {self.calls}"


def test_record_then_replay(tmp_path):
    path = tmp_path / "cassette.jsonl"
    inner = CountingLLM()
    rec = CachingChat(path, inner=inner, mode="record")
    msgs = [{"role": "user", "content": "q"}]
    assert rec.complete(msgs, json_mode=True) == "answer 1"
    assert rec.complete(msgs, json_mode=True) == "answer 1" and inner.calls == 1  # cached
    assert rec.last_call["cache"] == "hit" and rec.last_call["usage"]["total_tokens"] == 10

    replay = CachingChat(path, mode="replay", model="m")
    assert replay.complete(msgs, json_mode=True) == "answer 1"
    with pytest.raises(CacheMiss):
        replay.complete([{"role": "user", "content": "changed prompt"}], json_mode=True)
    assert call_key("m", True, msgs) != call_key("m", False, msgs)
    with pytest.raises(ValueError):
        CachingChat(path, mode="record")


def test_cohen_kappa():
    assert cohen_kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) == pytest.approx(1.0)
    assert cohen_kappa(["a", "a", "b", "b"], ["a", "b", "a", "b"]) == pytest.approx(0.0)
    assert cohen_kappa([], []) is None
    assert cohen_kappa(["a", "a"], ["a", "a"]) is None  # no variability: undefined


def test_render_shows_facts_and_extracts_not_the_verdict():
    arg = {
        "arg_id": "1:C1",
        "side": "charge",
        "strength": None,
        "statement": "S",
        "evidence": [{"key": "graph.in_degree", "value": "12"}],
        "citations": [{"chunk_id": "d:art4:1", "extract": "Funds from many sources"}],
    }
    text = render(arg)
    assert "graph.in_degree : 12" in text and "Funds from many sources" in text and "label" not in text


def _row(**kw):
    base = {
        "expected_refusal_without_llm": False,
        "after_drift": False,
        "status": "complet",
        "llm_calls": 2,
        "tokens": 100,
        "charges_proposed": 3,
        "charges_verified": 2,
        "citations_proposed": 4,
        "citations_rejected": 1,
        "discharges_proposed": 2,
        "discharges_kept": 2,
        "strengths": ["moyenne", "faible"],
        "events": {"charge/argument/rejete": 1},
        "rule": "R2",
        "action": "escalader",
        "confidence": "moyen",
        "drift_warning": False,
        "label_leak_markers": [],
        "label": "illicite",
    }
    return {**base, **kw}


def test_aggregate():
    rows = [
        _row(),
        _row(label="licite", action="classer", rule="R3"),
        _row(after_drift=True, drift_warning=True, confidence="faible"),
        _row(expected_refusal_without_llm=True, status="refus_sources_insuffisantes", llm_calls=0, rule="R0"),
    ]
    a = aggregate(rows)
    assert a["refusal_without_llm_when_no_pattern"] == {"num": 1, "den": 1, "rate": 1.0}
    assert a["charges_verified_over_proposed"]["num"] == 8 and a["charges_verified_over_proposed"]["den"] == 12
    assert a["drift_warning_when_after_drift"]["rate"] == 1.0
    assert a["actions_by_ground_truth_label"] == {"illicite": {"escalader": 2}, "licite": {"classer": 1}}
    assert a["label_leak_prompts"] == 0 and a["rules"]["R0"] == 1
