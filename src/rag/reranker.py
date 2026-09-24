"""Cross-encoder reranking.

Scores are passed through a sigmoid so they live in [0, 1]; the agent's
"no sufficient source" threshold (phase 4) is expressed on this scale.
"""

from __future__ import annotations

import logging

import numpy as np

from src.config import RerankerConfig

logger = logging.getLogger(__name__)


def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


class CrossEncoderReranker:
    def __init__(self, cfg: RerankerConfig) -> None:
        import torch
        from sentence_transformers import CrossEncoder

        self.cfg = cfg
        logger.info("Loading cross-encoder %s", cfg.model_name)
        # Identity activation: we want raw logits and apply the sigmoid ourselves,
        # independently of the library's default for the model.
        self.model = CrossEncoder(cfg.model_name, device=cfg.device, activation_fn=torch.nn.Identity())

    def score(self, query: str, passages: list[str]) -> np.ndarray:
        if not passages:
            return np.array([], dtype=np.float32)
        logits = self.model.predict(
            [(query, p) for p in passages],
            batch_size=self.cfg.batch_size,
            convert_to_numpy=True,
            show_progress_bar=False,
        )
        logits = np.asarray(logits, dtype=np.float32)
        if logits.ndim > 1:  # single-logit models may return shape (n, 1)
            logits = logits[:, 0]
        return sigmoid(logits)
