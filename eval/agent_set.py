"""Build the stratified agent-evaluation set (30 Elliptic transactions).

    python -m eval.agent_set            # writes eval/agent_set.json

Strata (label = Elliptic ground truth, used by the evaluation only, never by the agents):
* no behaviour pattern (refusal expected without any LLM call): 6, before and after the drift
* pattern, test period before the drift (t 35-42): 8 illicit + 8 licit
* pattern, from the drift (t >= 43): 3 illicit + 3 licit
* pattern, training / validation period (t <= 34): 1 illicit + 1 licit

"Pattern" means the risk report yields at least one retrieval query, exactly what the
investigator uses. Sampling is seeded, so the set is reproducible.
"""

from __future__ import annotations

import json
import sys

import numpy as np

from src.config import PROJECT_ROOT, get_config
from src.logging_setup import setup_logging
from src.risk.scorer import RiskScorer
from src.risk.store import LABELS_FILE

OUT = PROJECT_ROOT / "eval" / "agent_set.json"
SEED = 7
STRATA = [
    # name, time-step range, label, has pattern, count
    ("sans_motif_avant_derive_illicite", (35, 42), 1, False, 2),
    ("sans_motif_avant_derive_licite", (35, 42), 0, False, 2),
    ("sans_motif_derive_illicite", (43, 49), 1, False, 1),
    ("sans_motif_derive_licite", (43, 49), 0, False, 1),
    ("motif_avant_derive_illicite", (35, 42), 1, True, 8),
    ("motif_avant_derive_licite", (35, 42), 0, True, 8),
    ("motif_derive_illicite", (43, 49), 1, True, 3),
    ("motif_derive_licite", (43, 49), 0, True, 3),
    ("motif_entrainement_illicite", (1, 34), 1, True, 1),
    ("motif_entrainement_licite", (1, 34), 0, True, 1),
]


def main() -> int:
    setup_logging("WARNING")
    cfg = get_config()
    scorer = RiskScorer.from_config(cfg)
    store = scorer.store
    labels = np.load(cfg.paths.elliptic_cache_dir / LABELS_FILE)
    rng = np.random.default_rng(SEED)
    items = []
    for name, (lo, hi), label, has_pattern, count in STRATA:
        pool = np.flatnonzero((store.time_step >= lo) & (store.time_step <= hi) & (labels == label))
        rng.shuffle(pool)
        picked = 0
        for pos in pool:
            tx = int(store.tx_ids[pos])
            report = scorer.build_report(tx)
            if bool(report.retrieval_queries) != has_pattern:
                continue
            items.append(
                {
                    "tx_id": tx,
                    "stratum": name,
                    "time_step": int(store.time_step[pos]),
                    "label": "illicite" if label == 1 else "licite",
                    "patterns": [b.pattern for b in report.behaviour if b.query_en],
                    "expected_refusal_without_llm": not has_pattern,
                }
            )
            picked += 1
            if picked == count:
                break
        if picked < count:
            print(f"stratum {name}: only {picked}/{count} found")
            return 1
    OUT.write_text(json.dumps({"seed": SEED, "items": items}, indent=2), encoding="utf-8")
    print(f"Wrote {OUT.relative_to(PROJECT_ROOT)}: {len(items)} transactions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
