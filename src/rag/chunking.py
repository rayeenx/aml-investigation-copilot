"""Structure-aware chunking with sentence-level windows.

Blocks are first grouped by structural unit (an article, a recital, an annex, or
consecutive PDF paragraphs sharing the same heading), so a chunk never mixes two
articles or two report sections. Inside a group, sentences are packed into
windows of at most ``max_tokens`` tokens; consecutive windows share up to
``overlap_tokens`` tokens of trailing sentences.

Chunk ids are ``<doc_id>:<unit>:<k>`` (``unit`` = ``art18``, ``rct12``, ``anxIII``
or ``p7`` for the PDF page where the chunk starts), stable as long as the source
file and chunking parameters do not change.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass

from src.config import ChunkingConfig
from src.rag.schemas import Block, Chunk, SourceDocument

TokenCounter = Callable[[str], int]

# Split after sentence/list punctuation when followed by something that starts a new unit.
_SENTENCE_SPLIT = re.compile(r"(?<=[.;:!?])\s+(?=[\"“(\[A-Z0-9•\-–])")


def whitespace_token_counter(text: str) -> int:
    """Cheap approximation used in tests; production uses the embedder tokenizer."""
    return len(text.split())


@dataclass
class _Sentence:
    text: str
    n_tokens: int
    page: int | None


def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENTENCE_SPLIT.split(text) if s.strip()]


def _split_long(text: str, max_tokens: int, count: TokenCounter) -> list[str]:
    """Split one over-long sentence into word windows that fit ``max_tokens``."""
    words = text.split()
    pieces, current = [], []
    for word in words:
        candidate = " ".join([*current, word])
        if current and count(candidate) > max_tokens:
            pieces.append(" ".join(current))
            current = [word]
        else:
            current.append(word)
    if current:
        pieces.append(" ".join(current))
    return pieces


def _group_blocks(blocks: Iterable[Block]) -> list[list[Block]]:
    """Consecutive blocks of the same unit kind and section form one group.

    HTML units (art/rct/anx) are one group each. PDF paragraphs are grouped by
    heading across pages.
    """
    groups: list[list[Block]] = []
    for block in blocks:
        is_pdf = block.page is not None
        if groups:
            prev = groups[-1][-1]
            same = (
                prev.doc_id == block.doc_id
                and prev.section == block.section
                and (prev.unit == block.unit or (is_pdf and prev.page is not None))
            )
            if same:
                groups[-1].append(block)
                continue
        groups.append([block])
    return groups


def chunk_blocks(
    blocks: list[Block],
    source: SourceDocument,
    cfg: ChunkingConfig,
    count_tokens: TokenCounter = whitespace_token_counter,
) -> list[Chunk]:
    if cfg.overlap_tokens >= cfg.max_tokens:
        raise ValueError("overlap_tokens must be smaller than max_tokens")

    chunks: list[Chunk] = []
    unit_counters: dict[str, int] = {}

    for group in _group_blocks(blocks):
        sentences: list[_Sentence] = []
        for block in group:
            for sent in split_sentences(block.text):
                n = count_tokens(sent)
                if n > cfg.max_tokens:
                    sentences.extend(
                        _Sentence(p, count_tokens(p), block.page)
                        for p in _split_long(sent, cfg.max_tokens, count_tokens)
                    )
                else:
                    sentences.append(_Sentence(sent, n, block.page))

        for window in _windows(sentences, cfg):
            first = window[0]
            unit = f"p{first.page}" if first.page is not None else group[0].unit
            k = unit_counters.get(unit, 0) + 1
            unit_counters[unit] = k
            text = " ".join(s.text for s in window)
            pages = [s.page for s in window if s.page is not None]
            chunks.append(
                Chunk(
                    chunk_id=f"{source.doc_id}:{unit}:{k}",
                    doc_id=source.doc_id,
                    title=source.title,
                    section=group[0].section,
                    page=pages[0] if pages else None,
                    page_end=pages[-1] if pages else None,
                    text=text,
                    n_tokens=count_tokens(text),
                    source_url=source.landing_page or source.url,
                )
            )

    ids = [c.chunk_id for c in chunks]
    if len(ids) != len(set(ids)):
        raise AssertionError(f"Duplicate chunk ids in {source.doc_id}")
    return chunks


def _windows(sentences: list[_Sentence], cfg: ChunkingConfig) -> list[list[_Sentence]]:
    """Pack sentences into overlapping windows. Returns lists of sentences."""
    windows: list[list[_Sentence]] = []
    current: list[_Sentence] = []
    current_tokens = 0
    n_overlap = 0  # sentences at the start of ``current`` copied from the previous window

    for sent in sentences:
        if current and current_tokens + sent.n_tokens > cfg.max_tokens:
            windows.append(current)
            overlap = _tail_overlap(current, cfg.overlap_tokens)
            current, current_tokens, n_overlap = list(overlap), sum(s.n_tokens for s in overlap), len(overlap)
            # If overlap + new sentence does not fit, drop the overlap
            if current_tokens + sent.n_tokens > cfg.max_tokens:
                current, current_tokens, n_overlap = [], 0, 0
        current.append(sent)
        current_tokens += sent.n_tokens

    if current:
        new_part = current[n_overlap:]
        new_tokens = sum(s.n_tokens for s in new_part)
        if windows and new_tokens < cfg.min_tokens:
            windows[-1].extend(new_part)  # merge a tiny tail instead of creating a near-duplicate chunk
        else:
            windows.append(current)
    return windows


def _tail_overlap(window: list[_Sentence], overlap_tokens: int) -> list[_Sentence]:
    """Trailing sentences of ``window`` totalling at most ``overlap_tokens`` (never the whole window)."""
    tail: list[_Sentence] = []
    total = 0
    for sent in reversed(window[1:]):
        if total + sent.n_tokens > overlap_tokens:
            break
        tail.insert(0, sent)
        total += sent.n_tokens
    return tail


def index_text(chunk: Chunk) -> str:
    """Text fed to the embedder and BM25: section path + passage.

    The heading ("Article 18 - Enhanced due diligence", "Red flags related to
    transaction patterns") carries a lot of the meaning of short passages. The
    stored ``chunk.text`` stays the exact source passage used for citations.
    """
    return f"{chunk.section}\n{chunk.text}"
