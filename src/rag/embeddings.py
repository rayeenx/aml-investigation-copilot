"""Sentence-transformers wrapper (model configurable in config.yaml)."""

from __future__ import annotations

import logging

import numpy as np

from src.config import EmbeddingsConfig

logger = logging.getLogger(__name__)


class Embedder:
    def __init__(self, cfg: EmbeddingsConfig) -> None:
        from sentence_transformers import SentenceTransformer

        self.cfg = cfg
        logger.info("Loading embedding model %s", cfg.model_name)
        self.model = SentenceTransformer(cfg.model_name, device=cfg.device)

    @property
    def dim(self) -> int:
        return int(self.model.get_sentence_embedding_dimension())

    def count_tokens(self, text: str) -> int:
        """Token count with the model's own tokenizer (special tokens excluded)."""
        return len(self.model.tokenizer.encode(text, add_special_tokens=False))

    def encode_passages(self, texts: list[str]) -> np.ndarray:
        return self._encode([self.cfg.passage_prefix + t for t in texts], show_progress=True)

    def encode_query(self, query: str) -> np.ndarray:
        return self._encode([self.cfg.query_prefix + query])[0]

    def _encode(self, texts: list[str], show_progress: bool = False) -> np.ndarray:
        emb = self.model.encode(
            texts,
            batch_size=self.cfg.batch_size,
            normalize_embeddings=True,  # inner product == cosine similarity
            convert_to_numpy=True,
            show_progress_bar=show_progress,
        )
        return emb.astype(np.float32)
