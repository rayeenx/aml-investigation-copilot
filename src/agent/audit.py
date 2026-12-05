"""Append-only, hash-chained JSONL audit log of investigations.

Each line is one investigation run with its inputs, retrieved passages, full prompts,
raw LLM outputs, guardrail events, versions and the final report. Every record stores
the SHA-256 of the previous record and its own SHA-256 (computed over the record
without that field), so editing or deleting a past line breaks the chain and
``verify_chain`` reports where.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

GENESIS = "0" * 64


def _digest(record: dict[str, Any]) -> str:
    body = {k: v for k, v in record.items() if k != "record_sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class AuditLog:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def last_hash(self) -> str:
        if not self.path.exists():
            return GENESIS
        last = None
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    last = line
        return json.loads(last)["record_sha256"] if last else GENESIS

    def append(self, record: dict[str, Any]) -> str:
        """Write ``record`` as one line, chained to the previous one. Returns its hash."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        record = {**record, "prev_record_sha256": self.last_hash()}
        record["record_sha256"] = _digest(record)
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
        return record["record_sha256"]

    def records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        with open(self.path, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]


def verify_chain(path: Path) -> tuple[bool, int, str]:
    """Return (ok, number of records, message)."""
    prev = GENESIS
    n = 0
    if not Path(path).exists():
        return True, 0, "journal vide"
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, start=1):
            if not line.strip():
                continue
            rec = json.loads(line)
            n += 1
            if rec.get("prev_record_sha256") != prev:
                return False, n, f"ligne {lineno} : chaînage rompu (enregistrement précédent modifié ou supprimé)"
            if _digest(rec) != rec.get("record_sha256"):
                return False, n, f"ligne {lineno} : contenu modifié après écriture"
            prev = rec["record_sha256"]
    return True, n, f"{n} enregistrement(s), chaîne intègre"
