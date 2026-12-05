"""Run a full investigation on one Elliptic transaction and export the report (French).

    python -m scripts.investigate 22703664                  # md + pdf + json in data/reports/
    python -m scripts.investigate 22703664 --format md      # Markdown only
    python -m scripts.investigate 22703664 --out somewhere/

Two LLM calls (prosecution agent, Red Team) through Groq; everything else is code.
Each run is appended to the hash-chained audit log (paths.audit_log).
Exit code: 0 complete report, 3 refused (insufficient sources), 1 error.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.agent.export import export
from src.agent.investigator import Investigator
from src.config import get_config
from src.logging_setup import setup_logging


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tx_id", type=int)
    parser.add_argument("--format", default="md,pdf,json", help="comma-separated: md, pdf, json")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging("WARNING")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    investigator = Investigator.from_config(cfg)
    try:
        report = investigator.investigate(args.tx_id)
    except KeyError as exc:
        print(exc)
        return 1
    paths = export(report, args.out or cfg.paths.reports_dir, tuple(f.strip() for f in args.format.split(",")))

    print(report.summary)
    print(
        f"\nStatut : {report.status} | suggestion : {report.recommendation.intitule} ({report.recommendation.rule}) "
        f"| confiance : {report.confidence.level}"
    )
    if report.drift_warning:
        print(f"\n{report.drift_warning}")
    print(
        f"\nArguments à charge : {len(report.charges)} | à décharge : {len(report.discharges)} "
        f"| références réglementaires : {len(report.regulatory_basis)} "
        f"| événements de contrôle : {len(report.guardrails)}"
    )
    for e in report.guardrails:
        print(f"  [{e.agent}/{e.check}/{e.outcome}] {e.detail}")
    print(f"\nAnalyse {report.provenance.run_id} journalisée dans {report.provenance.audit_log}")
    for p in paths:
        print(f"  -> {p}")
    return 0 if report.status == "complet" else 3


if __name__ == "__main__":
    sys.exit(main())
