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


def looks_valid(path: Path, fmt: str) -> bool:
    """Cheap sanity check: right magic bytes, and for PDFs an end-of-file marker.

    A PDF without ``%%EOF`` near its end is a truncated download (interrupted
    browser download or copy), which PyMuPDF would try, slowly, to repair.
    """
    with open(path, "rb") as f:
        head = f.read(2048)
        if fmt != "pdf":
            return b"<html" in head.lower() or b"<?xml" in head.lower()
        f.seek(max(0, path.stat().st_size - 2048))
        tail = f.read()
    return head.startswith(b"%PDF") and b"%%EOF" in tail
