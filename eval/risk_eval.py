"""Evaluate the served Elliptic model on the temporal split and summarise its SHAP behaviour.

    python -m eval.risk_eval

The only place in the project that reads the ground-truth labels. Writes
eval/results/risk_model.json and risk_model.md; the README quotes those files only.

Metrics (labelled transactions only):
* average precision (AP) on validation (t in ]train_end, val_end]) and test (t > val_end)
* AP before / from the drift time step, with the positive rate and the lift AP / positive rate
* AP per test time step
* precision / recall on test of the "high risk" threshold used for counterparties
* mean |SHAP| of the top features on the test period and the local vs neighbourhood share
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
from sklearn.metrics import average_precision_score, precision_score, recall_score

from eval.common import git_commit
from src.config import PROJECT_ROOT, RiskConfig, get_config
from src.logging_setup import setup_logging
from src.risk.model import RiskModel
from src.risk.store import LABELS_FILE, MODEL_FILE, EllipticStore

TOP_FEATURES = 10


def ap(y: np.ndarray, p: np.ndarray) -> float | None:
    return float(average_precision_score(y, p)) if len(y) and y.min() != y.max() else None


def evaluate(store: EllipticStore, model: RiskModel, labels: np.ndarray, cfg: RiskConfig) -> dict:
    ts = store.time_step
    known = labels != -1
    val = known & (ts > cfg.train_end) & (ts <= cfg.val_end)
    test = known & (ts > cfg.val_end)
    p = store.scores.astype(np.float64)
    y = labels

    pre, post = test & (ts < cfg.drift_time_step), test & (ts >= cfg.drift_time_step)
    segments = {}
    for name, m in (("validation", val), ("test", test), ("test_before_drift", pre), ("test_from_drift", post)):
        rate = float(y[m].mean()) if m.any() else None
        a = ap(y[m], p[m])
        segments[name] = {
            "n": int(m.sum()),
            "n_illicit": int((y[m] == 1).sum()),
            "positive_rate": rate,
            "ap": a,
            "lift": (a / rate) if (a is not None and rate) else None,
        }
    per_step = {}
    for t in sorted(set(ts[test].tolist())):
        m = test & (ts == t)
        per_step[int(t)] = {"n": int(m.sum()), "n_illicit": int((y[m] == 1).sum()), "ap": ap(y[m], p[m])}

    thr = store.score_at_percentile(cfg.high_risk_percentile)
    pred = p[test] > thr
    threshold = {
        "percentile": cfg.high_risk_percentile,
        "score": thr,
        "test_precision": float(precision_score(y[test], pred, zero_division=0)),
        "test_recall": float(recall_score(y[test], pred, zero_division=0)),
        "test_flag_rate": float(pred.mean()),
    }

    X_test = np.asarray(store.X[np.flatnonzero(test)], dtype=np.float32)
    shap_values, base = model.explain(X_test)
    mean_abs = np.abs(shap_values).mean(axis=0)
    total = float(mean_abs.sum())
    order = np.argsort(-mean_abs)[:TOP_FEATURES]
    shap_summary = {
        "n_explained": int(len(X_test)),
        "base_value": base,
        "local_share": float(mean_abs[: cfg.n_local_features].sum() / total),
        "neighbourhood_share": float(mean_abs[cfg.n_local_features :].sum() / total),
        "top_features": [
            {
                "feature": f"f{j}",
                "group": "local" if j < cfg.n_local_features else "neighbourhood",
                "mean_abs_shap": float(mean_abs[j]),
                "share": float(mean_abs[j] / total),
            }
            for j in order
        ],
    }
    return {
        "segments": segments,
        "per_test_time_step": per_step,
        "high_risk_threshold": threshold,
        "shap": shap_summary,
    }


def to_markdown(r: dict) -> str:
    s, cfg = r["segments"], r["config"]
    lines = [
        f"LightGBM on Elliptic ({r['cache']['n_transactions']:,} transactions, {r['cache']['n_features']} features), "
        f"temporal split train ≤ {cfg['train_end']} / validation ≤ {cfg['val_end']} / test > {cfg['val_end']}. "
        "Labelled transactions only.\n",
        "| Segment | n | illicit | positive rate | AP | lift |",
        "|---|---|---|---|---|---|",
    ]
    for name, seg in s.items():
        a = f"{seg['ap']:.3f}" if seg["ap"] is not None else "n/a"
        lift = f"×{seg['lift']:.1f}" if seg["lift"] else "n/a"
        lines.append(f"| {name} | {seg['n']:,} | {seg['n_illicit']:,} | {seg['positive_rate']:.3f} | {a} | {lift} |")
    t = r["high_risk_threshold"]
    lines.append(
        f'\n"High risk" threshold = p{t["percentile"]:.0f} of training-period scores = {t["score"]:.3f}: on test it '
        f"flags {t['test_flag_rate']:.1%} of transactions with precision {t['test_precision']:.3f} "
        f"and recall {t['test_recall']:.3f}.\n"
    )
    lines.append("AP per test time step:\n")
    lines.append("| t | n | illicit | AP |\n|---|---|---|---|")
    for step, v in r["per_test_time_step"].items():
        a = f"{v['ap']:.3f}" if v["ap"] is not None else "n/a"
        lines.append(f"| {step} | {v['n']} | {v['n_illicit']} | {a} |")
    sh = r["shap"]
    lines.append(
        f"\nSHAP on the {sh['n_explained']:,} labelled test transactions: {sh['local_share']:.0%} of mean |SHAP| comes "
        f"from the transaction's own features (f0–f{cfg['n_local_features'] - 1}), {sh['neighbourhood_share']:.0%} "
        "from one-hop aggregated features.\n"
    )
    lines.append("| Feature | group | mean abs SHAP | share |\n|---|---|---|---|")
    for f in sh["top_features"]:
        lines.append(f"| {f['feature']} | {f['group']} | {f['mean_abs_shap']:.3f} | {f['share']:.1%} |")
    lines.append(f"\n_Generated by `python -m eval.risk_eval` on {r['generated_at'][:10]}._")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=PROJECT_ROOT / "eval" / "results")
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging("WARNING")
    cache_dir = cfg.paths.elliptic_cache_dir
    try:
        store = EllipticStore(cache_dir)
    except FileNotFoundError as exc:
        print(exc)
        return 1
    model = RiskModel.from_file(cache_dir / MODEL_FILE)
    labels = np.load(cache_dir / LABELS_FILE)

    results = {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "git_commit": git_commit(),
        "cache": {
            k: store.meta.get(k) for k in ("created_at", "model_sha256", "n_transactions", "n_features", "n_edges")
        },
        "config": cfg.risk.model_dump(),
        **evaluate(store, model, labels, cfg.risk),
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "risk_model.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    (args.out / "risk_model.md").write_text(to_markdown(results), encoding="utf-8")
    for name, seg in results["segments"].items():
        print(f"{name:18s} n={seg['n']:6d} AP={seg['ap']:.4f} lift=x{seg['lift']:.1f}")
    print(f"Saved {args.out / 'risk_model.json'} and .md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
