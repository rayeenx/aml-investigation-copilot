from __future__ import annotations

import pytest

from eval.metrics import hit_at_k, mean, recall_at_k, reciprocal_rank
from eval.retrieval_eval import aggregate
from eval.review import apply_review
from eval.testset import ExpectedPassage, TestItem, check_against_chunks, load_testset, save_testset
from src.rag.schemas import Chunk

RANKED = ["a", "b", "c", "d", "e"]


def test_recall_hit_rr():
    assert recall_at_k(RANKED, {"b", "z"}, 1) == 0.0
    assert recall_at_k(RANKED, {"b", "z"}, 3) == 0.5
    assert recall_at_k(RANKED, {"b", "d"}, 5) == 1.0
    assert hit_at_k(RANKED, {"c"}, 2) == 0.0 and hit_at_k(RANKED, {"c"}, 3) == 1.0
    assert reciprocal_rank(RANKED, {"c", "e"}) == pytest.approx(1 / 3)
    assert reciprocal_rank(RANKED, {"e"}, k=3) == 0.0
    assert mean([]) == 0.0
    with pytest.raises(ValueError):
        recall_at_k(RANKED, set(), 3)


def test_aggregate_means_per_question():
    rows = [
        {**{f"recall@{k}": 1.0 for k in (1, 3, 5, 10)}, **{f"hit@{k}": 1.0 for k in (1, 3, 5, 10)}, "rr": 1.0},
        {**{f"recall@{k}": 0.0 for k in (1, 3, 5, 10)}, **{f"hit@{k}": 0.0 for k in (1, 3, 5, 10)}, "rr": 0.5},
    ]
    agg = aggregate(rows)
    assert agg["recall@5"] == 0.5 and agg["mrr@10"] == 0.75 and agg["n"] == 2


def _chunk(cid: str, text: str) -> Chunk:
    return Chunk(chunk_id=cid, doc_id=cid.split(":")[0], title="t", section="s", text=text, n_tokens=len(text.split()))


def _item(qid: str, expected: list[tuple[str, str]], answerable: bool = True) -> TestItem:
    return TestItem(
        qid=qid,
        question=f"question {qid}?",
        category="c",
        style="analyst",
        answerable=answerable,
        expected=[ExpectedPassage(chunk_id=c, evidence=e) for c, e in expected],
    )


CHUNKS = [
    _chunk("d:art1:1", "Structuring transactions below reporting thresholds is a red flag."),
    _chunk("d:art1:2", "Mixing and tumbling services obscure the flow of funds."),
]


def test_evidence_check_detects_moved_passage():
    ok = _item("q1", [("d:art1:1", "below reporting thresholds")])
    moved = _item("q2", [("d:art1:1", "tumbling services obscure")])
    missing = _item("q3", [("d:art9:1", "tumbling services obscure")])
    problems = check_against_chunks([ok, moved, missing], CHUNKS)
    assert len(problems) == 2
    assert "q2" in problems[0] and "evidence not in chunk" in problems[0] and "d:art1:2" in problems[0]
    assert "q3" in problems[1] and "unknown chunk id" in problems[1]


def test_load_rejects_inconsistent_items(tmp_path):
    path = tmp_path / "t.jsonl"
    save_testset([_item("q1", [], answerable=True)], path)
    with pytest.raises(ValueError, match="without expected"):
        load_testset(path)
    save_testset([_item("q1", [("d:art1:1", "below reporting")]), _item("q1", [("d:art1:1", "below reporting")])], path)
    with pytest.raises(ValueError, match="Duplicate"):
        load_testset(path)


def test_apply_review_verdicts():
    chunks = {c.chunk_id: c for c in CHUNKS}
    items = [
        _item("q1", [("d:art1:1", "below reporting thresholds")]),
        _item("q2", [("d:art1:1", "below reporting thresholds")]),
        _item("q3", [("d:art1:1", "below reporting thresholds")]),
        _item("q4", [("d:art1:1", "below reporting thresholds")]),
    ]
    rows = [
        {"qid": "q1", "verdict": "ok", "corrected_chunk_ids": "", "comment": ""},
        {"qid": "q2", "verdict": "EDIT", "corrected_chunk_ids": "d:art1:1; d:art1:2", "comment": "add mixer"},
        {"qid": "q3", "verdict": "DROP", "corrected_chunk_ids": "", "comment": "ambiguous"},
        {"qid": "q4", "verdict": "", "corrected_chunk_ids": "", "comment": ""},
    ]
    out = {i.qid: i for i in apply_review(items, rows, chunks)}
    assert out["q1"].status == "validated"
    assert out["q2"].status == "validated" and out["q2"].relevant_ids == {"d:art1:1", "d:art1:2"}
    assert out["q2"].expected[0].evidence == "below reporting thresholds"  # original evidence kept
    assert "reviewer: add mixer" in out["q2"].notes
    assert out["q3"].status == "rejected"
    assert out["q4"].status == "draft"
    assert items[0].status == "draft"  # input not mutated


def test_apply_review_rejects_bad_input():
    chunks = {c.chunk_id: c for c in CHUNKS}
    items = [_item("q1", [("d:art1:1", "below reporting thresholds")])]
    with pytest.raises(ValueError, match="unknown verdict"):
        apply_review(items, [{"qid": "q1", "verdict": "MAYBE"}], chunks)
    with pytest.raises(ValueError, match="unknown chunk ids"):
        apply_review(items, [{"qid": "q1", "verdict": "EDIT", "corrected_chunk_ids": "d:art7:1"}], chunks)
