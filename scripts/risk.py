"""Show the code-derived risk report of one Elliptic transaction (no LLM involved).

python -m scripts.risk 230425980            # human-readable
python -m scripts.risk 230425980 --json     # RiskReport as JSON
"""

from __future__ import annotations

import argparse
import sys

from src.config import get_config
from src.logging_setup import setup_logging
from src.risk.scorer import RiskScorer


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tx_id", type=int)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    setup_logging("WARNING")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # French text on a cp1252 Windows console
    scorer = RiskScorer.from_config(get_config())
    try:
        report = scorer.build_report(args.tx_id)
    except KeyError as exc:
        print(exc)
        return 1
    if args.json:
        print(report.model_dump_json(indent=2))
        return 0

    r, g = report.risk, report.graph
    print(f"Transaction {r.tx_id} | time step {r.time_step} ({r.period}) | drift period: {r.after_drift}")
    print(f"Score {r.score:.4f} (> {r.score_percentile_train:.1f}% of training-period transactions)")
    print(
        f"Log-odds {r.raw_score:+.3f} = base {r.base_value:+.3f} + SHAP; "
        f"local {r.local_share:.0%} / neighbourhood {r.neighbourhood_share:.0%}"
    )
    print("\nTop SHAP contributions:")
    for c in r.top_contributions:
        print(f"  {c.feature:5s} {c.group:13s} z={c.value_z:+7.2f} (p{c.percentile_train:3.0f})  shap={c.shap:+.3f}")
    print(
        f"\nGraph: in={g.in_degree} out={g.out_degree} counterparties={g.n_counterparties} "
        f"high-risk={g.n_high_risk_counterparties} (>{g.high_risk_threshold:.2f}) chain={g.chain_length}"
    )
    print("\nBehaviour (FR):")
    for b in report.behaviour:
        print(f"  [{b.pattern}] {b.statement_fr}")
    print("\nRetrieval queries (EN):")
    for q in report.retrieval_queries:
        print(f"  - {q}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
