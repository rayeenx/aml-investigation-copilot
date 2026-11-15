"""Retrain the Elliptic LightGBM model from the cache with the original recipe, for reproducibility.

    python -m scripts.train_risk_model            # writes data/elliptic/lgbm_model_retrained.txt and compares
    python -m scripts.train_risk_model --replace  # also rebuilds the cache with the retrained model

Recipe (identical to the model shipped as LGBM_MODEL_PATH): LGBMClassifier, 300 trees,
learning rate 0.05, 63 leaves, scale_pos_weight = negatives/positives on train,
random_state 42, trained on labelled transactions of time steps <= train_end,
features standardised with the train-only scaler (already applied in the cache).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import lightgbm as lgb
import numpy as np
from sklearn.metrics import average_precision_score

from src.config import get_config, get_settings
from src.logging_setup import setup_logging
from src.risk.prepare import FEATURES_CSV, build_cache
from src.risk.store import LABELS_FILE, MODEL_FILE, EllipticStore

RETRAINED_FILE = "lgbm_model_retrained.txt"
PARAMS = {"n_estimators": 300, "learning_rate": 0.05, "num_leaves": 63, "random_state": 42, "n_jobs": -1, "verbose": -1}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--replace", action="store_true", help="rebuild the cache with the retrained model")
    args = parser.parse_args(argv)

    cfg, settings = get_config(), get_settings()
    setup_logging(cfg.logging.level)
    cache_dir = cfg.paths.elliptic_cache_dir
    store = EllipticStore(cache_dir)
    labels = np.load(cache_dir / LABELS_FILE)
    ts = store.time_step
    train = (labels != -1) & (ts <= cfg.risk.train_end)
    val = (labels != -1) & (ts > cfg.risk.train_end) & (ts <= cfg.risk.val_end)
    test = (labels != -1) & (ts > cfg.risk.val_end)

    X = np.asarray(store.X)
    pos_weight = float((labels[train] == 0).sum() / (labels[train] == 1).sum())
    model = lgb.LGBMClassifier(scale_pos_weight=pos_weight, **PARAMS)
    model.fit(X[train], labels[train])
    out = cache_dir / RETRAINED_FILE
    model.booster_.save_model(str(out))

    served = lgb.Booster(model_file=str(cache_dir / MODEL_FILE))
    print(f"{'':12s} {'AP val':>8s} {'AP test':>8s}")
    for name, booster in (("served", served), ("retrained", model.booster_)):
        p = booster.predict(X)
        ap_val, ap_test = average_precision_score(labels[val], p[val]), average_precision_score(labels[test], p[test])
        print(f"{name:12s} {ap_val:8.4f} {ap_test:8.4f}")
    diff = np.abs(served.predict(X[test]) - model.booster_.predict(X[test]))
    print(f"max |p_served - p_retrained| on test: {diff.max():.4f} (mean {diff.mean():.5f})")
    print(f"Saved {out}")

    if args.replace:
        if not settings.elliptic_dir or not (Path(settings.elliptic_dir) / FEATURES_CSV).exists():
            print("ELLIPTIC_DIR is needed to rebuild the cache")
            return 1
        build_cache(Path(settings.elliptic_dir), out, cache_dir, cfg.risk)
        print("Cache rebuilt with the retrained model")
    return 0


if __name__ == "__main__":
    sys.exit(main())
