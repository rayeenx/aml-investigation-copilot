"""Regulatory watch: extract requirements from the corpus and build the dashboard data.

    python -m scripts.regwatch                 # rules only (seconds, no LLM)
    python -m scripts.regwatch --llm 20        # + LLM summary / second opinion on 20 high-impact requirements

Writes (paths.regwatch_dir):
  requirements.jsonl  one Requirement per line (verbatim source sentence, chunk id, rules applied)
  dashboard.json      KPIs, deadlines, alerts and follow-up actions (reads the investigation audit log)
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter

from src.agent.audit import AuditLog
from src.agent.corpus import CorpusInfo
from src.config import get_config, get_settings
from src.logging_setup import setup_logging
from src.rag.index import CHUNKS_FILE, read_chunks
from src.rag.sources import load_sources
from src.regwatch.dashboard import build_dashboard
from src.regwatch.extract import extract_deadlines, extract_requirements
from src.regwatch.schemas import THEME_LABELS


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--llm", type=int, default=0, metavar="N", help="LLM review of N high-impact requirements")
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging("WARNING")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    chunks = read_chunks(cfg.paths.index_dir / CHUNKS_FILE)
    info = CorpusInfo(load_sources(cfg.paths.sources_file))
    requirements = extract_requirements(chunks, info)
    deadlines = extract_deadlines(chunks, info)

    out = cfg.paths.regwatch_dir
    out.mkdir(parents=True, exist_ok=True)
    if args.llm:
        from src.llm import GroqChat
        from src.regwatch.llm_review import review

        reviewed, rejected = review(requirements, GroqChat(get_settings(), cfg.llm), out / "llm_cache.jsonl", args.llm)
        agree = sum(1 for r in requirements if r.llm_review and r.llm_review.agrees_with_rules)
        print(
            f"LLM : {reviewed} exigence(s) revue(s), {rejected} rejetée(s), accord avec les règles : {agree}/{reviewed}"
        )

    with open(out / "requirements.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in requirements:
            f.write(r.model_dump_json() + "\n")
    dashboard = build_dashboard(requirements, deadlines, AuditLog(cfg.paths.audit_log).records())
    (out / "dashboard.json").write_text(dashboard.model_dump_json(indent=2), encoding="utf-8")

    print(f"{len(requirements)} exigences extraites ({json.dumps(dict(Counter(r.impact for r in requirements)))})")
    for theme, n in dashboard.by_theme.items():
        fort = dashboard.theme_impact_matrix[theme]["fort"]
        print(f"  {THEME_LABELS[theme]:48s} {n:4d}  (dont {fort} à impact fort)")
    print("\nÉchéances :")
    for d in dashboard.deadlines:
        print(f"  {d.date_fr:18s} {'en vigueur' if d.in_force else 'à venir':10s} {d.reference} — {d.document[:60]}")
    print(f"\nEnquêtes suivies : {dashboard.investigations_total} {dashboard.investigations_by_action}")
    print(f"Alertes : {len(dashboard.alerts)} | actions à suivre : {len(dashboard.actions)}")
    print(f"\nÉcrit : {out / 'requirements.jsonl'} et {out / 'dashboard.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
