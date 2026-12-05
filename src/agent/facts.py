"""Turn a ``RiskReport`` into the flat list of facts the agents may cite.

Every fact has a stable key (``graph.out_degree``, ``shap.f52``...). Agents must
reference these keys as evidence, and the guardrails check that every number an
agent writes can be traced back to one of these values or to a cited excerpt.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from src.config import PROJECT_ROOT, RiskConfig
from src.risk.schemas import RiskReport

PERFORMANCE_FILE = PROJECT_ROOT / "eval" / "results" / "risk_model.json"
FORBIDDEN_KEYS = {"label", "labels", "class", "y", "y_true", "ground_truth", "is_illicit", "illicit"}

_PERIOD_FR = {"train": "entraînement", "validation": "validation", "test": "test"}


class LabelLeakError(RuntimeError):
    """Raised when ground truth is about to reach an agent."""


def model_performance(path: Path = PERFORMANCE_FILE) -> dict[str, float] | None:
    """AP before / from the drift time step, as written by ``python -m eval.risk_eval`` (None if not run)."""
    if not path.exists():
        return None
    seg = json.loads(path.read_text(encoding="utf-8"))["segments"]
    try:
        return {
            "ap_test": float(seg["test"]["ap"]),
            "ap_before_drift": float(seg["test_before_drift"]["ap"]),
            "ap_from_drift": float(seg["test_from_drift"]["ap"]),
        }
    except (KeyError, TypeError):
        return None


def _fmt(x: float, digits: int = 4) -> str:
    """Fixed-point without trailing zeros: 0.989400 -> '0.9894', 1.000000 -> '1'."""
    return f"{x:.{digits}f}".rstrip("0").rstrip(".")


def build_facts(
    report: RiskReport, cfg: RiskConfig, performance: dict[str, float] | None = None
) -> tuple[dict[str, str], list[float]]:
    """Return ``(facts, numbers)``: key -> French display value, and every numeric value the facts carry."""
    r, g = report.risk, report.graph
    facts: dict[str, str] = {}
    numbers: list[float] = []

    def add(key: str, value: str, *nums: float) -> None:
        facts[key] = value
        numbers.extend(float(n) for n in nums)

    add("risk.score", _fmt(r.score, 6), r.score, 100 * r.score)  # also written as a percentage
    add(
        "risk.score_percentile_train",
        f"{r.score_percentile_train:.1f} (% des transactions de la période d'entraînement ayant un score inférieur)",
        r.score_percentile_train,
    )
    add("risk.time_step", str(r.time_step), r.time_step)
    add("risk.period", f"{_PERIOD_FR[r.period]} (découpage temporel du modèle)")
    add("risk.after_drift", "oui" if r.after_drift else "non")
    add("risk.local_share", f"{r.local_share:.0%} de l'explication SHAP", r.local_share, 100 * r.local_share)
    add(
        "risk.neighbourhood_share",
        f"{r.neighbourhood_share:.0%} de l'explication SHAP",
        r.neighbourhood_share,
        100 * r.neighbourhood_share,
    )
    for c in r.top_contributions:
        group = "propre à la transaction" if c.group == "local" else "agrégée sur le voisinage"
        add(
            f"shap.{c.feature}",
            f"contribution {c.shap:+.3f} (log-odds) ; valeur standardisée {c.value_z:+.2f}, "
            f"percentile {c.percentile_train:.0f} sur l'entraînement ; caractéristique anonyme {group}",
            c.shap,
            c.value_z,
            c.percentile_train,
        )

    add("graph.in_degree", str(g.in_degree), g.in_degree)
    add("graph.out_degree", str(g.out_degree), g.out_degree)
    add("graph.n_counterparties", str(g.n_counterparties), g.n_counterparties)
    add("graph.n_high_risk_counterparties", str(g.n_high_risk_counterparties), g.n_high_risk_counterparties)
    add(
        "graph.share_high_risk_counterparties",
        f"{g.share_high_risk_counterparties:.0%}",
        g.share_high_risk_counterparties,
        100 * g.share_high_risk_counterparties,
    )
    if g.max_counterparty_score is not None:
        add(
            "graph.max_counterparty_score",
            _fmt(g.max_counterparty_score, 6),
            g.max_counterparty_score,
            100 * g.max_counterparty_score,
        )
    add("graph.high_risk_threshold", _fmt(g.high_risk_threshold, 4), g.high_risk_threshold)
    add("graph.in_degree_threshold", str(g.in_degree_threshold), g.in_degree_threshold)
    add("graph.out_degree_threshold", str(g.out_degree_threshold), g.out_degree_threshold)
    add("graph.pass_through", "oui" if g.pass_through else "non")
    add("graph.chain_length", str(g.chain_length), g.chain_length)

    for b in report.behaviour:
        add(f"behaviour.{b.pattern}", b.statement_fr)
    for i, caveat in enumerate(report.caveats, start=1):
        add(f"data.limit_{i}", caveat)

    add("config.drift_time_step", str(cfg.drift_time_step), cfg.drift_time_step)
    add("config.train_end", str(cfg.train_end), cfg.train_end)
    if performance:
        add("model.ap_test", _fmt(performance["ap_test"], 3), performance["ap_test"])
        add("model.ap_before_drift", _fmt(performance["ap_before_drift"], 3), performance["ap_before_drift"])
        add("model.ap_from_drift", _fmt(performance["ap_from_drift"], 3), performance["ap_from_drift"])
    for value in facts.values():  # numbers written inside fact texts (caveats, statements)
        numbers.extend(_numbers_in(value))
    return facts, numbers


_NUM = re.compile(r"(?<![\w.,])[-+−]?\d+(?:[.,]\d+)?")


def _numbers_in(text: str) -> list[float]:
    out = []
    for m in _NUM.finditer(text):
        try:
            out.append(float(m.group(0).replace(",", ".").replace("−", "-")))
        except ValueError:
            continue
    return out


def assert_no_label(payload: object, path: str = "$") -> None:
    """Recursively refuse any mapping key that looks like ground truth."""
    if isinstance(payload, dict):
        for key, value in payload.items():
            k = str(key).lower()
            if k in FORBIDDEN_KEYS or k.endswith(".label") or k.startswith("label"):
                raise LabelLeakError(f"forbidden key {key!r} at {path}")
            assert_no_label(value, f"{path}.{key}")
    elif isinstance(payload, (list, tuple)):
        for i, value in enumerate(payload):
            assert_no_label(value, f"{path}[{i}]")
