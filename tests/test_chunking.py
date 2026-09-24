from __future__ import annotations

import re

import pytest

from src.config import ChunkingConfig
from src.rag.chunking import chunk_blocks, split_sentences, whitespace_token_counter
from src.rag.schemas import Block


def _sentences(n: int, words: int = 8, prefix: str = "S") -> str:
    return " ".join(f"{prefix}{i} " + " ".join(["word"] * (words - 1)) + "." for i in range(n))


def test_split_sentences_keeps_all_text():
    text = "First sentence. Second one; (a) item a; (b) item b. Third?"
    parts = split_sentences(text)
    assert parts == ["First sentence.", "Second one;", "(a) item a;", "(b) item b.", "Third?"]


def test_chunks_respect_max_tokens_and_overlap(source, chunking_cfg):
    block = Block(doc_id=source.doc_id, section="Article 1", unit="art1", text=_sentences(20))
    chunks = chunk_blocks([block], source, chunking_cfg)

    assert len(chunks) > 1
    # a tiny tail may be merged into the last chunk: allow max + min tokens
    assert all(c.n_tokens <= chunking_cfg.max_tokens + chunking_cfg.min_tokens for c in chunks)
    assert all(c.n_tokens <= chunking_cfg.max_tokens for c in chunks[:-1])
    for prev, nxt in zip(chunks, chunks[1:], strict=False):
        last_sentence = split_sentences(prev.text)[-1]
        assert nxt.text.startswith(last_sentence), "consecutive chunks must share trailing sentences"


def test_no_overlap_when_disabled(source):
    cfg = ChunkingConfig(max_tokens=40, overlap_tokens=0, min_tokens=0)
    block = Block(doc_id=source.doc_id, section="A", unit="art1", text=_sentences(10))
    chunks = chunk_blocks([block], source, cfg)
    rebuilt = " ".join(c.text for c in chunks)
    assert rebuilt == block.text


def test_chunk_ids_are_unique_and_citable(source, chunking_cfg):
    blocks = [
        Block(doc_id=source.doc_id, section="Article 1", unit="art1", text=_sentences(12)),
        Block(doc_id=source.doc_id, section="Article 2", unit="art2", text=_sentences(3)),
    ]
    chunks = chunk_blocks(blocks, source, chunking_cfg)
    ids = [c.chunk_id for c in chunks]
    assert len(ids) == len(set(ids))
    assert all(re.fullmatch(r"test-doc:art[12]:\d+", i) for i in ids)
    assert ids[0] == "test-doc:art1:1"


def test_articles_are_never_mixed(source, chunking_cfg):
    blocks = [
        Block(doc_id=source.doc_id, section="Article 1", unit="art1", text="Alpha " * 5 + "."),
        Block(doc_id=source.doc_id, section="Article 2", unit="art2", text="Beta " * 5 + "."),
    ]
    chunks = chunk_blocks(blocks, source, chunking_cfg)
    assert [c.section for c in chunks] == ["Article 1", "Article 2"]
    assert "Beta" not in chunks[0].text


def test_pdf_paragraphs_grouped_across_pages_with_page_metadata(source, chunking_cfg):
    blocks = [
        Block(doc_id=source.doc_id, section="Red flags", unit="p3", text=_sentences(4, prefix="A"), page=3),
        Block(doc_id=source.doc_id, section="Red flags", unit="p4", text=_sentences(4, prefix="B"), page=4),
        Block(doc_id=source.doc_id, section="Case studies", unit="p4", text=_sentences(2, prefix="C"), page=4),
    ]
    chunks = chunk_blocks(blocks, source, chunking_cfg)
    red = [c for c in chunks if c.section == "Red flags"]
    assert red[0].page == 3
    assert any(c.page_end == 4 for c in red)
    assert chunks[-1].section == "Case studies" and chunks[-1].chunk_id.startswith("test-doc:p4:")


def test_tiny_tail_is_merged(source):
    cfg = ChunkingConfig(max_tokens=20, overlap_tokens=0, min_tokens=5)
    text = _sentences(2, words=10) + " Tiny end."
    chunks = chunk_blocks([Block(doc_id=source.doc_id, section="A", unit="art1", text=text)], source, cfg)
    # 20 tokens fill the first window; the 2-token tail (< min_tokens) is merged, not a new chunk
    assert len(chunks) == 1
    assert chunks[0].text.endswith("Tiny end.") and chunks[0].n_tokens == 22


def test_overlong_sentence_is_split(source, chunking_cfg):
    long_sentence = " ".join(f"w{i}" for i in range(100)) + "."
    chunks = chunk_blocks(
        [Block(doc_id=source.doc_id, section="A", unit="art1", text=long_sentence)], source, chunking_cfg
    )
    assert all(whitespace_token_counter(c.text) <= chunking_cfg.max_tokens + chunking_cfg.min_tokens for c in chunks)
    assert "w0" in chunks[0].text and "w99." in chunks[-1].text


def test_overlap_must_be_smaller_than_max(source):
    with pytest.raises(ValueError):
        chunk_blocks([], source, ChunkingConfig(max_tokens=10, overlap_tokens=10, min_tokens=0))
