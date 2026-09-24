"""Chunk store + FAISS vector index, persisted under ``paths.index_dir``.

Files:
* ``chunks.jsonl``  - one Chunk per line (exact passage text + metadata)
* ``vectors.faiss`` - IndexFlatIP over L2-normalised embeddings (exact cosine search)
* ``meta.json``     - embedding model, dimension and chunking parameters, checked at load
"""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from pathlib import Path

import faiss
import numpy as np

from src.rag.schemas import Chunk

logger = logging.getLogger(__name__)

CHUNKS_FILE = "chunks.jsonl"
VECTORS_FILE = "vectors.faiss"
META_FILE = "meta.json"


def write_chunks(chunks: list[Chunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(c.model_dump_json() + "\n")


def read_chunks(path: Path) -> list[Chunk]:
    with open(path, encoding="utf-8") as f:
        return [Chunk.model_validate_json(line) for line in f if line.strip()]


class VectorIndex:
    def __init__(self, chunks: list[Chunk], index: faiss.Index, meta: dict) -> None:
        if index.ntotal != len(chunks):
            raise ValueError(f"Index has {index.ntotal} vectors but {len(chunks)} chunks")
        self.chunks = chunks
        self.index = index
        self.meta = meta
        self.by_id = {c.chunk_id: c for c in chunks}

    @classmethod
    def build(cls, chunks: list[Chunk], embeddings: np.ndarray, meta: dict) -> VectorIndex:
        if embeddings.ndim != 2 or embeddings.shape[0] != len(chunks):
            raise ValueError("embeddings must be (n_chunks, dim)")
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(np.ascontiguousarray(embeddings, dtype=np.float32))
        meta = {
            **meta,
            "n_chunks": len(chunks),
            "dim": int(embeddings.shape[1]),
            "built_at": datetime.now(UTC).isoformat(),
        }
        return cls(chunks, index, meta)

    def save(self, index_dir: Path) -> None:
        index_dir.mkdir(parents=True, exist_ok=True)
        write_chunks(self.chunks, index_dir / CHUNKS_FILE)
        (index_dir / VECTORS_FILE).write_bytes(faiss.serialize_index(self.index).tobytes())
        (index_dir / META_FILE).write_text(json.dumps(self.meta, indent=2), encoding="utf-8")
        logger.info("Saved index with %d chunks to %s", len(self.chunks), index_dir)

    @classmethod
    def load(cls, index_dir: Path, expected_model: str | None = None) -> VectorIndex:
        if not (index_dir / META_FILE).exists():
            raise FileNotFoundError(f"No index in {index_dir}. Run: python -m scripts.build_index")
        meta = json.loads((index_dir / META_FILE).read_text(encoding="utf-8"))
        if expected_model and meta.get("embedding_model") != expected_model:
            raise ValueError(
                f"Index built with {meta.get('embedding_model')!r} but config uses {expected_model!r}; "
                "rebuild the index"
            )
        chunks = read_chunks(index_dir / CHUNKS_FILE)
        # (de)serialise through Python file I/O: faiss' own path handling breaks on non-ASCII Windows paths
        data = np.frombuffer((index_dir / VECTORS_FILE).read_bytes(), dtype=np.uint8)
        index = faiss.deserialize_index(data)
        return cls(chunks, index, meta)

    def search(self, query_vec: np.ndarray, top_k: int) -> list[tuple[str, float]]:
        top_k = min(top_k, len(self.chunks))
        scores, idx = self.index.search(query_vec.reshape(1, -1).astype(np.float32), top_k)
        return [(self.chunks[i].chunk_id, float(s)) for s, i in zip(scores[0], idx[0], strict=True) if i >= 0]
