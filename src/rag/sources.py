"""Loading the source list and locating downloaded files."""

from __future__ import annotations

from pathlib import Path

import yaml

from src.rag.schemas import SourceDocument


def load_sources(path: Path) -> list[SourceDocument]:
    with open(path, encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    docs = [SourceDocument.model_validate(d) for d in raw["documents"]]
    ids = [d.doc_id for d in docs]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate doc_id in {path}")
    return docs


def raw_path(raw_dir: Path, doc: SourceDocument) -> Path:
    return raw_dir / f"{doc.doc_id}.{doc.format}"
