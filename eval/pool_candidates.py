"""Build the candidate pool used to label a test question (TREC-style pooling).

    python -m eval.pool_candidates --question "..." --keywords "mixer,tumbl" [--depth 10]

Candidates = union of the top ``depth`` of the four retrieval modes + every
chunk matching one of the keywords (case-insensitive substring). Labelling
from this pool rather than from a single mode avoids favouring the system
under evaluation. Pooled output lists, for each candidate, which modes found
it, so a reviewer can also spot passages that no mode retrieved.
"""

from __future__ import annotations

import argparse
import sys
import textwrap

from src.config import get_config
from src.logging_setup import setup_logging
from src.rag.retriever import HybridRetriever, RetrievalMode


def pool(retriever: HybridRetriever, question: str, keywords: list[str], depth: int) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for mode in RetrievalMode:
        for rank, p in enumerate(retriever.search(question, top_k=depth, mode=mode), start=1):
            found.setdefault(p.chunk_id, []).append(f"{mode.value}#{rank}")
    for chunk in retriever.vector_index.chunks:
        text = f"{chunk.section} {chunk.text}".lower()
        hits = [k for k in keywords if k and k.lower() in text]
        if hits:
            found.setdefault(chunk.chunk_id, []).append("kw:" + "|".join(hits))
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--question", required=True)
    parser.add_argument("--keywords", default="", help="comma-separated substrings")
    parser.add_argument("--depth", type=int, default=10)
    parser.add_argument("--width", type=int, default=400, help="characters of passage text to show")
    args = parser.parse_args(argv)

    setup_logging("WARNING")
    retriever = HybridRetriever.from_config(get_config(), with_reranker=True)
    found = pool(retriever, args.question, [k.strip() for k in args.keywords.split(",")], args.depth)
    print(f"Q: {args.question}\n{len(found)} candidates\n")
    for cid, sources in found.items():
        chunk = retriever.get_chunk(cid)
        print(f"[{cid}] <- {', '.join(sources)}")
        print(f"   {chunk.section[:110]}")
        print(textwrap.indent(textwrap.fill(chunk.text[: args.width], 110), "   "), "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
