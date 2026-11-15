"""Read-only access to the Elliptic cache built by ``scripts/prepare_elliptic.py``.

The cache replaces the 690 MB features CSV with memory-mapped arrays so that a
single transaction can be looked up in milliseconds. Ground-truth labels are
stored in the cache (``labels.npy``) for the evaluation script only; this class
deliberately does not load them.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

META_FILE = "meta.json"
MODEL_FILE = "lgbm_model.txt"
LABELS_FILE = "labels.npy"  # read by eval/risk_eval.py only
ARRAYS = (
    "tx_ids",
    "time_step",
    "X_scaled",
    "scores",
    "in_ptr",
    "in_idx",
    "out_ptr",
    "out_idx",
    "train_scores_sorted",
    "feature_quantiles",
)


class EllipticStore:
    def __init__(self, cache_dir: Path) -> None:
        self.cache_dir = Path(cache_dir)
        meta_path = self.cache_dir / META_FILE
        if not meta_path.exists():
            raise FileNotFoundError(
                f"Elliptic cache not found at {self.cache_dir}. Run `python -m scripts.prepare_elliptic` first."
            )
        self.meta: dict = json.loads(meta_path.read_text(encoding="utf-8"))
        arr = {name: np.load(self.cache_dir / f"{name}.npy", mmap_mode="r") for name in ARRAYS}
        self.tx_ids: np.ndarray = np.asarray(arr["tx_ids"])
        self.time_step: np.ndarray = np.asarray(arr["time_step"])
        self.X: np.ndarray = arr["X_scaled"]  # stays memory-mapped
        self.scores: np.ndarray = np.asarray(arr["scores"])
        self.in_ptr, self.in_idx = np.asarray(arr["in_ptr"]), np.asarray(arr["in_idx"])
        self.out_ptr, self.out_idx = np.asarray(arr["out_ptr"]), np.asarray(arr["out_idx"])
        self.train_scores_sorted: np.ndarray = np.asarray(arr["train_scores_sorted"])
        self.feature_quantiles: np.ndarray = np.asarray(arr["feature_quantiles"])  # (n_features, 101)
        self._order = np.argsort(self.tx_ids, kind="stable")
        self._sorted_ids = self.tx_ids[self._order]
        self.in_degree: np.ndarray = np.diff(self.in_ptr)
        self.out_degree: np.ndarray = np.diff(self.out_ptr)

    # -- lookup -----------------------------------------------------------------
    def __len__(self) -> int:
        return int(len(self.tx_ids))

    @property
    def n_features(self) -> int:
        return int(self.X.shape[1])

    def position(self, tx_id: int) -> int:
        i = int(np.searchsorted(self._sorted_ids, tx_id))
        if i >= len(self._sorted_ids) or self._sorted_ids[i] != tx_id:
            raise KeyError(f"unknown Elliptic transaction id {tx_id}")
        return int(self._order[i])

    def features(self, pos: int) -> np.ndarray:
        return np.array(self.X[pos], dtype=np.float32)

    def predecessors(self, pos: int) -> np.ndarray:
        """Positions of the transactions whose outputs feed ``pos``."""
        return self.in_idx[self.in_ptr[pos] : self.in_ptr[pos + 1]]

    def successors(self, pos: int) -> np.ndarray:
        """Positions of the transactions that spend the outputs of ``pos``."""
        return self.out_idx[self.out_ptr[pos] : self.out_ptr[pos + 1]]

    # -- reference distributions (training period) ---------------------------------
    def score_percentile(self, score: float) -> float:
        """Share of training-period transactions scored below ``score`` (0-100)."""
        n = len(self.train_scores_sorted)
        return 100.0 * float(np.searchsorted(self.train_scores_sorted, score, side="right")) / n

    def score_at_percentile(self, pct: float) -> float:
        return float(np.quantile(self.train_scores_sorted, pct / 100.0))

    def feature_percentile(self, j: int, value: float) -> float:
        q = self.feature_quantiles[j]
        return float(np.clip(np.searchsorted(q, value, side="right") - 1, 0, 100))

    def degree_threshold(self, kind: str, pct: float) -> int:
        deg = self.in_degree if kind == "in" else self.out_degree
        return int(np.quantile(deg, pct / 100.0))
