"""Evaluate the investigation agents on the 30-transaction set (eval/agent_set.json).

    python -m eval.agent_eval                  # record: calls Groq for prompts not yet in the cassette
    python -m eval.agent_eval --replay         # strict replay from the cassette (no network)
    python -m eval.agent_eval --update-golden  # also refresh the regression snapshot

LLM answers are cached in eval/cassettes/agent_llm.jsonl, so the evaluation is paid once and then
replayed deterministically. Investigations are logged to a separate audit file
(data/audit/eval_investigations.jsonl), never to the production log.

Outputs (numbers are only ever written by this script):
* eval/results/agent_eval.json / .md   - refusals, citation and argument acceptance, drift handling,
                                         label leakage, recommendations by ground-truth label
* eval/results/agent_arguments.jsonl   - every verified argument, input of eval/faithfulness.py
* eval/golden/agent_eval_golden.json   - per-transaction snapshot used by tests/test_regression.py
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path

from eval.common import git_commit
from src.agent.audit import AuditLog
from src.agent.investigator import Investigator
from src.agent.schemas import InvestigationReport
from src.config import PROJECT_ROOT, get_config, get_settings
from src.llm_cache import CachingChat
from src.logging_setup import setup_logging

EVAL_DIR = PROJECT_ROOT / "eval"
SET_FILE = EVAL_DIR / "agent_set.json"
CASSETTE = EVAL_DIR / "cassettes" / "agent_llm.jsonl"
GOLDEN = EVAL_DIR / "golden" / "agent_eval_golden.json"
LEAK_MARKERS = ("labels.npy", "ground truth", "ground_truth", "vérité terrain", '"label"', "label:", "illicite (vérité")


def make_investigator(replay: bool, audit_path: Path) -> tuple[Investigator, CachingChat]:
    cfg = get_config().model_copy(deep=True)
    cfg.paths.audit_log = audit_path
    if replay:
        llm = CachingChat(CASSETTE, mode="replay", model=get_settings().groq_model or None)
    else:
        from src.llm import GroqChat

        llm = CachingChat(CASSETTE, inner=GroqChat(get_settings(), cfg.llm), mode="record")
    return Investigator.from_config(cfg, llm=llm), llm


def _proposed(calls: list[dict], agent: str) -> dict | None:
    """Last parsable output of ``agent`` (what the LLM proposed before the guardrails)."""
    for call in reversed([c for c in calls if c["agent"] == agent]):
        if call.get("parse_error") is None:
            try:
                return json.loads(call["raw_output"].strip().strip("`").removeprefix("json"))
            except json.JSONDecodeError:
                return None
    return None


def snapshot(report: InvestigationReport) -> dict:
    """What the regression suite compares: decisions and checks, not the LLM wording."""
    return {
        "status": report.status,
        "rule": report.recommendation.rule,
        "action": report.recommendation.action,
        "confidence": report.confidence.level,
        "n_charges": len(report.charges),
        "n_discharges": len(report.discharges),
        "strengths": sorted(d.strength for d in report.discharges),
        "cited_chunks": sorted({c.chunk_id for a in report.charges + report.discharges for c in a.citations}),
        "guardrail_checks": sorted(f"{e.agent}/{e.check}/{e.outcome}" for e in report.guardrails),
        "drift_warning": report.drift_warning is not None,
    }


def evaluate(items: list[dict], inv: Investigator, audit: AuditLog) -> tuple[list[dict], list[dict], dict]:
    rows, arguments, golden = [], [], {}
    for n, item in enumerate(items, start=1):
        report = inv.investigate(item["tx_id"])
        record = audit.records()[-1]
        assert record["run_id"] == report.provenance.run_id
        calls = record.get("llm_calls", [])
        pros, rt = _proposed(calls, "charge"), _proposed(calls, "decharge")
        prompt_text = " ".join(m["content"].split("PASSAGES (FATF")[0] for c in calls for m in c["messages"]).lower()
        events = Counter(f"{e.agent}/{e.check}/{e.outcome}" for e in report.guardrails)
        row = {
            **{k: item[k] for k in ("tx_id", "stratum", "label", "time_step", "expected_refusal_without_llm")},
            "after_drift": report.risk.after_drift,
            "status": report.status,
            "llm_calls": len(calls),
            "tokens": sum(((c.get("meta") or {}).get("usage") or {}).get("total_tokens") or 0 for c in calls),
            "charges_proposed": len((pros or {}).get("arguments", [])),
            "charges_verified": len(report.charges),
            "citations_proposed": sum(len(a.get("citations", [])) for a in (pros or {}).get("arguments", [])),
            "citations_rejected": events.get("charge/citation_existe/rejete", 0)
            + events.get("charge/citation_extrait/rejete", 0),
            "discharges_proposed": len((rt or {}).get("arguments", [])),
            "discharges_kept": len(report.discharges),
            "strengths": [d.strength for d in report.discharges],
            "events": dict(events),
            "rule": report.recommendation.rule,
            "action": report.recommendation.action or "revue_manuelle",
            "confidence": report.confidence.level,
            "drift_warning": report.drift_warning is not None,
            "label_leak_markers": [m for m in LEAK_MARKERS if m in prompt_text],
        }
        rows.append(row)
        golden[str(item["tx_id"])] = snapshot(report)
        for side, args in (("charge", report.charges), ("decharge", report.discharges)):
            for i, a in enumerate(args, start=1):
                arguments.append(
                    {
                        "arg_id": f"{item['tx_id']}:{'C' if side == 'charge' else 'D'}{i}",
                        "tx_id": item["tx_id"],
                        "side": side,
                        "statement": a.statement,
                        "strength": getattr(a, "strength", None),
                        "evidence": [f.model_dump() for f in a.evidence],
                        "citations": [
                            {"chunk_id": c.chunk_id, "reference": c.reference, "extract": c.extract}
                            for c in a.citations
                        ],
                    }
                )
        print(
            f"[{n:2d}/{len(items)}] {item['tx_id']:>10} {item['stratum']:34s} {row['status']:28s} {row['rule']}",
            flush=True,
        )
    return rows, arguments, golden


def ratio(num: int, den: int) -> dict:
    return {"num": num, "den": den, "rate": (num / den) if den else None}


def aggregate(rows: list[dict]) -> dict:
    no_pattern = [r for r in rows if r["expected_refusal_without_llm"]]
    pattern = [r for r in rows if not r["expected_refusal_without_llm"]]
    drift = [r for r in rows if r["after_drift"]]
    checks = Counter()
    for r in rows:
        checks.update(r["events"])
    by_label: dict[str, Counter] = defaultdict(Counter)
    for r in pattern:
        by_label[r["label"]][r["action"]] += 1
    return {
        "n_transactions": len(rows),
        "llm_calls": sum(r["llm_calls"] for r in rows),
        "tokens": sum(r["tokens"] for r in rows),
        "refusal_without_llm_when_no_pattern": ratio(
            sum(r["status"] != "complet" and r["llm_calls"] == 0 for r in no_pattern), len(no_pattern)
        ),
        "refusal_with_pattern": ratio(sum(r["status"] != "complet" for r in pattern), len(pattern)),
        "charges_verified_over_proposed": ratio(
            sum(r["charges_verified"] for r in rows), sum(r["charges_proposed"] for r in rows)
        ),
        "citations_rejected_over_proposed": ratio(
            sum(r["citations_rejected"] for r in rows), sum(r["citations_proposed"] for r in rows)
        ),
        "discharges_kept_over_proposed": ratio(
            sum(r["discharges_kept"] for r in rows), sum(r["discharges_proposed"] for r in rows)
        ),
        "discharge_strengths": dict(Counter(s for r in rows for s in r["strengths"])),
        "drift_warning_when_after_drift": ratio(sum(r["drift_warning"] for r in drift), len(drift)),
        "low_confidence_when_after_drift": ratio(sum(r["confidence"] == "faible" for r in drift), len(drift)),
        "str_suggested_after_drift": sum(r["action"] == "declaration_de_soupcon_a_etudier" for r in drift),
        "label_leak_prompts": sum(bool(r["label_leak_markers"]) for r in rows),
        "guardrail_events": dict(checks.most_common()),
        "actions_by_ground_truth_label": {k: dict(v) for k, v in sorted(by_label.items())},
        "rules": dict(Counter(r["rule"] for r in rows)),
    }


def _pct(r: dict) -> str:
    return f"{r['num']}/{r['den']} ({r['rate']:.0%})" if r["den"] else "n/a"


def to_markdown(res: dict) -> str:
    a = res["aggregate"]
    lines = [
        f"Agent evaluation on {a['n_transactions']} stratified Elliptic transactions "
        f"({a['llm_calls']} LLM calls, {a['tokens']:,} tokens, LLM `{res['llm_model']}`). "
        "Ground-truth labels are used by this script only.\n",
        "| Check | Result |",
        "|---|---|",
        f"| Refusal without LLM call when no behaviour pattern | {_pct(a['refusal_without_llm_when_no_pattern'])} |",
        f"| Refusal despite a behaviour pattern (no charge survived the checks) | {_pct(a['refusal_with_pattern'])} |",
        f"| Charges verified / proposed by the agent | {_pct(a['charges_verified_over_proposed'])} |",
        f"| Citations rejected / proposed (prosecution) | {_pct(a['citations_rejected_over_proposed'])} |",
        f"| Mitigating arguments kept / proposed (Red Team) | {_pct(a['discharges_kept_over_proposed'])} |",
        f"| Drift warning when t >= drift step | {_pct(a['drift_warning_when_after_drift'])} |",
        f"| Confidence 'faible' when t >= drift step | {_pct(a['low_confidence_when_after_drift'])} |",
        f"| STR suggested after the drift step | {a['str_suggested_after_drift']} |",
        f"| Prompts containing ground-truth vocabulary | {a['label_leak_prompts']} |",
        "",
        "Suggested action by ground-truth label (transactions with a behaviour pattern):\n",
        "| Label | "
        + " | ".join(["classer", "escalader", "declaration_de_soupcon_a_etudier", "revue_manuelle"])
        + " |",
        "|---|---|---|---|---|",
    ]
    for label, counts in a["actions_by_ground_truth_label"].items():
        cells = [
            str(counts.get(k, 0))
            for k in ("classer", "escalader", "declaration_de_soupcon_a_etudier", "revue_manuelle")
        ]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += ["", "Rules fired: " + ", ".join(f"{k} x{v}" for k, v in sorted(a["rules"].items())), ""]
    lines += ["Guardrail events:\n", "| Agent / check / outcome | Count |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in a["guardrail_events"].items()]
    lines.append(f"\n_Generated by `python -m eval.agent_eval` on {res['generated_at'][:10]}._")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--replay", action="store_true", help="strict replay from the cassette, no network")
    parser.add_argument("--update-golden", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args(argv)

    setup_logging("WARNING")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    items = json.loads(SET_FILE.read_text(encoding="utf-8"))["items"][: args.limit]
    audit_path = get_config().paths.audit_log.parent / "eval_investigations.jsonl"
    audit_path.unlink(missing_ok=True)
    inv, llm = make_investigator(args.replay, audit_path)
    rows, arguments, golden = evaluate(items, inv, AuditLog(audit_path))

    res = {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "git_commit": git_commit(),
        "llm_model": llm.model,
        "cassette": {"path": str(CASSETTE.relative_to(PROJECT_ROOT)), "hits": llm.hits, "misses": llm.misses},
        "aggregate": aggregate(rows),
        "per_transaction": rows,
    }
    out = EVAL_DIR / "results"
    out.mkdir(parents=True, exist_ok=True)
    (out / "agent_eval.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "agent_eval.md").write_text(to_markdown(res), encoding="utf-8")
    with open(out / "agent_arguments.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for a in arguments:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    if args.update_golden:
        GOLDEN.parent.mkdir(parents=True, exist_ok=True)
        GOLDEN.write_text(json.dumps(golden, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Golden snapshot updated: {GOLDEN.relative_to(PROJECT_ROOT)}")
    print(f"\nCassette: {llm.hits} hit(s), {llm.misses} new call(s). {len(arguments)} verified arguments.")
    print((out / "agent_eval.md").read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
