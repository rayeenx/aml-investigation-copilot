"""Record / replay wrapper around a chat client.

Each call is keyed by the SHA-256 of (model, json_mode, messages). In ``record`` mode a miss
calls the real client and appends the answer to a JSONL "cassette"; in ``replay`` mode a miss
raises ``CacheMiss``. The evaluation is therefore paid once, then replayed for free and
deterministically, and the regression suite fails loudly when a code change alters a prompt.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Literal

from src.llm import ChatClient


class CacheMiss(KeyError):
    """The prompt is not in the cassette: something upstream (retrieval, facts, prompt) changed."""


def call_key(model: str | None, json_mode: bool, messages: list[dict[str, Any]]) -> str:
    payload = json.dumps({"model": model, "json": json_mode, "messages": messages}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class CachingChat:
    def __init__(
        self,
        path: Path,
        inner: ChatClient | None = None,
        mode: Literal["record", "replay"] = "record",
        model: str | None = None,
    ) -> None:
        if mode == "record" and inner is None:
            raise ValueError("record mode needs a real client")
        self.path = Path(path)
        self.inner = inner
        self.mode = mode
        self.model = model or getattr(inner, "model", None)
        self.last_call: dict[str, Any] = {}
        self.hits = self.misses = 0
        self._cache: dict[str, dict[str, Any]] = {}
        if self.path.exists():
            with open(self.path, encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        row = json.loads(line)
                        self._cache[row["key"]] = row

    def complete(self, messages: list[dict[str, Any]], *, json_mode: bool = False) -> str:
        key = call_key(self.model, json_mode, messages)
        if key in self._cache:
            self.hits += 1
            row = self._cache[key]
            self.last_call = {**row.get("meta", {}), "cache": "hit"}
            return row["response"]
        if self.mode == "replay":
            raise CacheMiss(
                f"prompt {key[:12]} not in {self.path.name}: re-record the cassette if the change is intended"
            )
        self.misses += 1
        response = self.inner.complete(messages, json_mode=json_mode)
        meta = dict(getattr(self.inner, "last_call", {}) or {})
        row = {"key": key, "response": response, "meta": meta}
        self._cache[key] = row
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        self.last_call = {**meta, "cache": "miss"}
        return response
