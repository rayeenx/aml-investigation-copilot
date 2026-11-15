"""Build the Elliptic cache from the raw Kaggle CSVs and the pickled LightGBM model.

Reproduces the preprocessing the model was trained with (train-only StandardScaler on
the 165 features, time step = column 1) and adds everything the copilot needs at
query time: scores for every transaction, a CSR view of the graph, training-period
reference distributions and the model exported in LightGBM's native text format
(independent of scikit-learn / pickle versions).
"""

from __future__ import annotations

import hashlib
import json
import logging
from datetime import UTC, datetime
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

from src.config import RiskConfig
from src.risk.store import LABELS_FILE, META_FILE, MODEL_FILE

logger = logging.getLogger(__name__)

FEATURES_CSV = "elliptic_txs_features.csv"
CLASSES_CSV = "elliptic_txs_classes.csv"
EDGES_CSV = "elliptic_txs_edgelist.csv"
N_QUANTILES = 101


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_booster(model_path: Path) -> lgb.Booster:
    """Accept a joblib/pickle LGBMClassifier or a native LightGBM text model."""
    if model_path.suffix in {".pkl", ".joblib"}:
        import joblib

        model = joblib.load(model_path)
        return model.booster_ if hasattr(model, "booster_") else model
    return lgb.Booster(model_file=str(model_path))


def csr(edges_from: np.ndarray, edges_to: np.ndarray, n: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (ptr, idx) such that idx[ptr[i]:ptr[i+1]] are the ``edges_to`` of node ``i``."""
    order = np.argsort(edges_from, kind="stable")
    counts = np.bincount(edges_from, minlength=n)
    ptr = np.zeros(n + 1, dtype=np.int64)
    np.cumsum(counts, out=ptr[1:])
    return ptr.astype(np.int32), edges_to[order].astype(np.int32)


def build_cache(elliptic_dir: Path, model_path: Path, cache_dir: Path, cfg: RiskConfig) -> dict:
    cache_dir.mkdir(parents=True, exist_ok=True)

    logger.info("Loading %s (this takes ~30 s)", FEATURES_CSV)
    feats = pd.read_csv(elliptic_dir / FEATURES_CSV, header=None, dtype=np.float64)
    tx_ids = feats[0].to_numpy().astype(np.int64)
    time_step = feats[1].to_numpy().astype(np.int16)
    X_raw = feats.drop(columns=[0, 1]).to_numpy(dtype=np.float32)
    del feats
    n, n_features = X_raw.shape
    if len(np.unique(tx_ids)) != n:
        raise ValueError("duplicate transaction ids in the features file")

    classes = pd.read_csv(elliptic_dir / CLASSES_CSV)
    known = classes[classes["class"].astype(str) != "unknown"]
    known_labels = known["class"].astype(int).map({1: 1, 2: 0}).to_numpy()
    label_map = dict(zip(known["txId"].to_numpy(), known_labels, strict=True))
    labels = np.array([label_map.get(t, -1) for t in tx_ids], dtype=np.int8)

    # Train-only standardisation, exactly as in the training pipeline
    train_period = time_step <= cfg.train_end
    train_rows = train_period & (labels != -1)
    mean = X_raw[train_rows].mean(axis=0, dtype=np.float64)
    std = X_raw[train_rows].std(axis=0, dtype=np.float64)
    scale = np.where(std == 0, 1.0, std)  # sklearn convention for constant columns
    X = ((X_raw - mean) / scale).astype(np.float32)
    del X_raw

    booster = load_booster(model_path)
    if booster.num_feature() != n_features:
        raise ValueError(f"model expects {booster.num_feature()} features, data has {n_features}")
    logger.info("Scoring %d transactions", n)
    scores = np.asarray(booster.predict(X), dtype=np.float32)

    edges = pd.read_csv(elliptic_dir / EDGES_CSV)
    pos = pd.Series(np.arange(n), index=tx_ids)
    src = pos.reindex(edges["txId1"].to_numpy()).to_numpy()
    dst = pos.reindex(edges["txId2"].to_numpy()).to_numpy()
    keep = ~(np.isnan(src) | np.isnan(dst))
    src, dst = src[keep].astype(np.int64), dst[keep].astype(np.int64)
    out_ptr, out_idx = csr(src, dst, n)  # successors
    in_ptr, in_idx = csr(dst, src, n)  # predecessors

    train_scores_sorted = np.sort(scores[train_period])
    quantiles = np.quantile(X[train_rows], np.linspace(0, 1, N_QUANTILES), axis=0).T.astype(np.float32)

    arrays = {
        "tx_ids": tx_ids,
        "time_step": time_step,
        "X_scaled": X,
        "scores": scores,
        "in_ptr": in_ptr,
        "in_idx": in_idx,
        "out_ptr": out_ptr,
        "out_idx": out_idx,
        "train_scores_sorted": train_scores_sorted,
        "feature_quantiles": quantiles,
    }
    for name, arr in arrays.items():
        np.save(cache_dir / f"{name}.npy", arr)
    np.save(cache_dir / LABELS_FILE, labels)
    np.savez(cache_dir / "scaler.npz", mean=mean, scale=scale)
    booster.save_model(str(cache_dir / MODEL_FILE))

    in_degree, out_degree = np.diff(in_ptr), np.diff(out_ptr)
    meta = {
        "created_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "elliptic_dir": str(elliptic_dir),
        "model_path": str(model_path),
        "model_sha256": sha256(model_path),
        "lightgbm_version": lgb.__version__,
        "n_transactions": int(n),
        "n_features": int(n_features),
        "n_edges": int(len(src)),
        "n_edges_dropped": int((~keep).sum()),
        "time_steps": [int(time_step.min()), int(time_step.max())],
        "split": {
            "train_end": cfg.train_end,
            "val_end": cfg.val_end,
            "n_train_labelled": int(train_rows.sum()),
            "n_val_labelled": int(((time_step > cfg.train_end) & (time_step <= cfg.val_end) & (labels != -1)).sum()),
            "n_test_labelled": int(((time_step > cfg.val_end) & (labels != -1)).sum()),
            "n_unlabelled": int((labels == -1).sum()),
        },
        "train_period_score_percentiles": {
            f"p{p}": float(np.quantile(train_scores_sorted, p / 100)) for p in (50, 90, 95, 99)
        },
        "degree_percentiles": {
            "in": {f"p{p}": int(np.quantile(in_degree, p / 100)) for p in (50, 90, 99)},
            "out": {f"p{p}": int(np.quantile(out_degree, p / 100)) for p in (50, 90, 99)},
        },
    }
    (cache_dir / META_FILE).write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta
