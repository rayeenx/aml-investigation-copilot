"""Ask a question to the cited RAG (phase-1 baseline, no agent).

python -m scripts.ask "What red flags relate to mixing services?"
"""

from __future__ import annotations

import argparse
import sys

from src.config import get_config, get_settings
from src.llm import GroqChat
from src.logging_setup import setup_logging
from src.rag.answer import answer_question
from src.rag.retriever import HybridRetriever


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cited RAG answer")
    parser.add_argument("question")
    parser.add_argument("-k", type=int, default=None)
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging("WARNING")
    result = answer_question(args.question, HybridRetriever.from_config(cfg), GroqChat(get_settings(), cfg.llm), args.k)

    print(result.answer)
    print("\nSources:")
    for p in result.passages:
        mark = "*" if p.chunk_id in result.cited_ids else " "
        print(f" {mark} [{p.chunk_id}] rerank={p.score:.3f} {p.section[:90]}")
    if result.invalid_citations:
        print(f"\nWARNING: invalid citations (not retrieved or malformed): {result.invalid_citations}")
    if result.uncited:
        print("\nWARNING: the answer contains no recognised citation; do not rely on it")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
