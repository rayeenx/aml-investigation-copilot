"""Query the index from the command line.

python -m scripts.search "peeling chain through many addresses" --mode hybrid_rerank -k 5
"""

from __future__ import annotations

import argparse
import sys
import textwrap

from src.config import get_config
from src.logging_setup import setup_logging
from src.rag.retriever import HybridRetriever, RetrievalMode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search the AML document index")
    parser.add_argument("query")
    parser.add_argument("--mode", choices=[m.value for m in RetrievalMode], default=RetrievalMode.HYBRID_RERANK.value)
    parser.add_argument("-k", type=int, default=5)
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging("WARNING")
    retriever = HybridRetriever.from_config(cfg, with_reranker=args.mode == RetrievalMode.HYBRID_RERANK)
    for i, p in enumerate(retriever.search(args.query, top_k=args.k, mode=args.mode), start=1):
        print(f"\n#{i} [{p.chunk_id}] score={p.score:.4f} (vec rank={p.vector_rank}, bm25 rank={p.bm25_rank})")
        print(f"   {p.section}" + (f" | p. {p.page}" if p.page else ""))
        print(textwrap.indent(textwrap.fill(p.text[:600] + ("..." if len(p.text) > 600 else ""), 100), "   "))
    return 0


if __name__ == "__main__":
    sys.exit(main())
