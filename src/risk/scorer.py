"""``get_risk_score(tx_id)`` and the full code-derived report consumed by the agents."""

from __future__ import annotations

import logging
from pathlib import Path

import numpy as np

from src.config import AppConfig, RiskConfig
from src.risk.descriptors import CAVEATS, describe, graph_descriptors
from src.risk.model import RiskModel
from src.risk.schemas import GraphDescriptors, Period, RiskReport, RiskScore, ShapContribution
from src.risk.store import MODEL_FILE, EllipticStore

logger = logging.getLogger(__name__)


class RiskScorer:
    def __init__(self, store: EllipticStore, model: RiskModel, cfg: RiskConfig) -> None:
        if store.n_features != model.n_features:
            raise ValueError(f"cache has {store.n_features} features, model expects {model.n_features}")
        self.store = store
        self.model = model
        self.cfg = cfg

    @classmethod
    def from_config(cls, cfg: AppConfig) -> RiskScorer:
        cache_dir = Path(cfg.paths.elliptic_cache_dir)
        return cls(EllipticStore(cache_dir), RiskModel.from_file(cache_dir / MODEL_FILE), cfg.risk)

    # -- helpers --------------------------------------------------------------------
    def period(self, time_step: int) -> Period:
        if time_step <= self.cfg.train_end:
            return "train"
        if time_step <= self.cfg.val_end:
            return "validation"
        return "test"

    def _group(self, j: int) -> str:
        return "local" if j < self.cfg.n_local_features else "neighbourhood"

    # -- public API -----------------------------------------------------------------
    def get_risk_score(self, tx_id: int) -> RiskScore:
        pos = self.store.position(tx_id)
        x = self.store.features(pos)
        shap_values, base = self.model.explain(x)
        shap_row = shap_values[0]
        raw = float(base + shap_row.sum())
        score = float(1.0 / (1.0 + np.exp(-raw)))
        abs_total = float(np.abs(shap_row).sum()) or 1.0
        local = float(np.abs(shap_row[: self.cfg.n_local_features]).sum()) / abs_total

        top = np.argsort(-np.abs(shap_row))[: self.cfg.top_contributions]
        contributions = [
            ShapContribution(
                feature=f"f{j}",
                group=self._group(int(j)),
                value_z=float(x[j]),
                percentile_train=self.store.feature_percentile(int(j), float(x[j])),
                shap=float(shap_row[j]),
            )
            for j in top
        ]
        ts = int(self.store.time_step[pos])
        return RiskScore(
            tx_id=int(tx_id),
            score=score,
            score_percentile_train=self.store.score_percentile(score),
            time_step=ts,
            period=self.period(ts),
            after_drift=ts >= self.cfg.drift_time_step,
            base_value=float(base),
            raw_score=raw,
            top_contributions=contributions,
            local_share=local,
            neighbourhood_share=1.0 - local,
        )

    def get_graph_descriptors(self, tx_id: int) -> GraphDescriptors:
        return graph_descriptors(self.store, self.store.position(tx_id), self.cfg)

    def build_report(self, tx_id: int) -> RiskReport:
        risk = self.get_risk_score(tx_id)
        graph = self.get_graph_descriptors(tx_id)
        behaviour = describe(risk, graph, self.cfg)
        queries = [b.query_en for b in behaviour if b.query_en]
        logger.debug("report(%s): score=%.3f patterns=%s", tx_id, risk.score, [b.pattern for b in behaviour])
        return RiskReport(risk=risk, graph=graph, behaviour=behaviour, retrieval_queries=queries, caveats=list(CAVEATS))
