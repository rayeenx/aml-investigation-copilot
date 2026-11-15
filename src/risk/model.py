"""LightGBM booster wrapper: probabilities and exact TreeSHAP explanations."""

from __future__ import annotations

import warnings
from pathlib import Path

import lightgbm as lgb
import numpy as np


class RiskModel:
    def __init__(self, booster: lgb.Booster) -> None:
        self.booster = booster
        self._explainer = None

    @classmethod
    def from_file(cls, path: Path) -> RiskModel:
        return cls(lgb.Booster(model_file=str(path)))

    @property
    def n_features(self) -> int:
        return int(self.booster.num_feature())

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """Probability of the illicit class, shape (n,)."""
        return np.asarray(self.booster.predict(np.atleast_2d(X)), dtype=np.float64)

    def predict_raw(self, X: np.ndarray) -> np.ndarray:
        """Log-odds, shape (n,)."""
        return np.asarray(self.booster.predict(np.atleast_2d(X), raw_score=True), dtype=np.float64)

    def explain(self, X: np.ndarray) -> tuple[np.ndarray, float]:
        """Exact TreeSHAP values in log-odds units, shape (n, n_features), plus the base value.

        Invariant: ``base + shap.sum(axis=1) == predict_raw(X)``.
        """
        import shap  # heavy import, only when an explanation is requested

        if self._explainer is None:
            self._explainer = shap.TreeExplainer(self.booster)
        with warnings.catch_warnings():
            # shap warns that binary LightGBM output "has changed to a list"; both layouts are handled below
            warnings.filterwarnings("ignore", message=".*LightGBM binary classifier.*")
            values = np.asarray(self._explainer.shap_values(np.atleast_2d(X)), dtype=np.float64)
        if values.ndim == 3:  # older shap versions return one array per class
            values = values[..., -1] if values.shape[-1] == 2 else values[-1]
        base = self._explainer.expected_value
        base = float(np.ravel(base)[-1]) if np.ndim(base) else float(base)
        return values, base
