"""Parse, chunk, embed and index every downloaded document.

    python -m scripts.build_index

Documents listed in sources.yaml but not yet downloaded are skipped with a
warning (the index then records which documents it contains in meta.json).
"""

from __future__ import annotations

import logging
import statistics
import sys

from src.config import get_config
from src.logging_setup import setup_logging
from src.rag.chunking import chunk_blocks, index_text
from src.rag.embeddings import Embedder
from src.rag.index import VectorIndex, write_chunks
from src.rag.parsing import NoTextLayerError, parse_document
from src.rag.schemas import Chunk
from src.rag.sources import load_sources, looks_valid, raw_path

logger = logging.getLogger("build_index")


def main() -> int:
    cfg = get_config()
    setup_logging(cfg.logging.level)
    embedder = Embedder(cfg.embeddings)

    all_chunks: list[Chunk] = []
    included, skipped = [], []
    for doc in load_sources(cfg.paths.sources_file):
        path = raw_path(cfg.paths.raw_dir, doc)
        if not path.exists():
            logger.warning("%s: %s not found, skipped (run scripts.download_docs)", doc.doc_id, path.name)
            skipped.append(doc.doc_id)
            continue
        if not looks_valid(path, doc.format):
            logger.warning("%s: %s is invalid or truncated, skipped (re-download it)", doc.doc_id, path.name)
            skipped.append(doc.doc_id)
            continue
        try:
            blocks = parse_document(path, doc.doc_id, doc.format)
        except NoTextLayerError as exc:
            logger.error("%s: %s", doc.doc_id, exc)
            skipped.append(doc.doc_id)
            continue
        chunks = chunk_blocks(blocks, doc, cfg.chunking, count_tokens=embedder.count_tokens)
        sizes = [c.n_tokens for c in chunks]
        logger.info(
            "%s: %d chunks (tokens mean=%.0f max=%d)", doc.doc_id, len(chunks), statistics.mean(sizes), max(sizes)
        )
        all_chunks.extend(chunks)
        included.append(doc.doc_id)

    if not all_chunks:
        logger.error("No documents to index")
        return 1

    write_chunks(all_chunks, cfg.paths.processed_dir / "chunks.jsonl")
    embeddings = embedder.encode_passages([index_text(c) for c in all_chunks])
    meta = {
        "embedding_model": cfg.embeddings.model_name,
        "chunking": cfg.chunking.model_dump(),
        "documents": included,
        "skipped_documents": skipped,
    }
    VectorIndex.build(all_chunks, embeddings, meta).save(cfg.paths.index_dir)
    print(f"Indexed {len(all_chunks)} chunks from {len(included)} documents. Skipped: {skipped or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
