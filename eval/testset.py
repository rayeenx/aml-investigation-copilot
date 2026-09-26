"""Test set schema, loading and consistency checks.

Each expected passage stores its ``chunk_id`` and an ``evidence`` string: an
exact excerpt of the passage. If the chunking changes, ``check_against_chunks``
reports ids whose text no longer contains the evidence and suggests the chunk
that now does, so labels survive re-chunking.

``status`` tracks human validation: only items marked ``validated`` by the
reviewer may be reported as a hand-validated test set.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from src.rag.schemas import Chunk

Status = Literal["draft", "validated", "rejected"]


class ExpectedPassage(BaseModel):
    chunk_id: str
    evidence: str = Field(min_length=10, description="Exact excerpt of the passage that answers the question")


class TestItem(BaseModel):
    __test__ = False  # not a pytest test class despite the name

    qid: str
    question: str
    category: str  # e.g. va_red_flags, va_guidance, pml, eu_law
    style: Literal["analyst", "behaviour", "legal"]  # how the query is phrased
    answerable: bool = True
    expected: list[ExpectedPassage] = []
    status: Status = "draft"
    notes: str = ""

    @property
    def relevant_ids(self) -> set[str]:
        return {e.chunk_id for e in self.expected}


def load_testset(path: Path) -> list[TestItem]:
    with open(path, encoding="utf-8") as f:
        items = [TestItem.model_validate_json(line) for line in f if line.strip()]
    qids = [i.qid for i in items]
    if len(qids) != len(set(qids)):
        raise ValueError(f"Duplicate qid in {path}")
    for item in items:
        if item.answerable and not item.expected:
            raise ValueError(f"{item.qid}: answerable item without expected passages")
        if not item.answerable and item.expected:
            raise ValueError(f"{item.qid}: unanswerable item with expected passages")
    return items


def save_testset(items: list[TestItem], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for item in items:
            f.write(item.model_dump_json(exclude_defaults=False) + "\n")


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _norm(text: str) -> str:
    return " ".join(text.split()).lower()


def check_against_chunks(items: list[TestItem], chunks: list[Chunk]) -> list[str]:
    """Return human-readable problems (missing ids, evidence not found, suggested remaps)."""
    by_id = {c.chunk_id: c for c in chunks}
    problems = []
    for item in items:
        for exp in item.expected:
            chunk = by_id.get(exp.chunk_id)
            if chunk is not None and _norm(exp.evidence) in _norm(chunk.text):
                continue
            doc_id = exp.chunk_id.split(":", 1)[0]
            candidates = [c.chunk_id for c in chunks if c.doc_id == doc_id and _norm(exp.evidence) in _norm(c.text)]
            reason = "unknown chunk id" if chunk is None else "evidence not in chunk"
            problems.append(f"{item.qid}: {exp.chunk_id} {reason}; evidence found in {candidates or 'no chunk'}")
    return problems


def status_summary(items: list[TestItem]) -> dict[str, int]:
    summary = {"total": len(items), "draft": 0, "validated": 0, "rejected": 0}
    for item in items:
        summary[item.status] += 1
    return summary


def dumps_item(item: TestItem) -> str:
    return json.dumps(item.model_dump(), ensure_ascii=False)
