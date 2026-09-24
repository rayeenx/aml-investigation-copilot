from __future__ import annotations

from pathlib import Path

from src.config import PROJECT_ROOT, load_config
from src.rag.sources import load_sources, looks_valid, raw_path


def test_config_paths_resolved_against_root():
    cfg = load_config(Path("config.yaml"))
    assert cfg.paths.raw_dir.is_absolute()
    assert cfg.paths.raw_dir == PROJECT_ROOT / "data" / "raw"
    assert cfg.chunking.overlap_tokens < cfg.chunking.max_tokens


def test_sources_file_is_valid():
    cfg = load_config(Path("config.yaml"))
    docs = load_sources(cfg.paths.sources_file)
    assert {d.format for d in docs} <= {"pdf", "html"}
    assert any(d.publisher == "FATF" for d in docs) and any(d.publisher == "EUR-Lex" for d in docs)
    assert raw_path(cfg.paths.raw_dir, docs[0]).name == f"{docs[0].doc_id}.{docs[0].format}"


def test_looks_valid_rejects_challenge_pages(tmp_path):
    pdf = tmp_path / "a.pdf"
    pdf.write_bytes(b"%PDF-1.7 ... trailer\n%%EOF\n")
    truncated = tmp_path / "t.pdf"
    truncated.write_bytes(b"%PDF-1.7 " + b"x" * 5000)  # interrupted download: no EOF marker
    assert not looks_valid(truncated, "pdf")
    fake = tmp_path / "b.pdf"
    fake.write_bytes(b"<!DOCTYPE html><html>Just a moment...</html>")
    assert looks_valid(pdf, "pdf")
    assert not looks_valid(fake, "pdf")
    assert looks_valid(fake, "html")
