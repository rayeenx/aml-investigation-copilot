"""Faithfulness of the verified arguments: LLM judge on every argument + human validation of a sample.

    python -m eval.faithfulness judge     # judge all arguments of eval/results/agent_arguments.jsonl,
                                          # export the review sample (eval/review/faithfulness_review.csv/.md)
    python -m eval.faithfulness report    # read the reviewer's labels, write eval/results/faithfulness.json/.md

The guardrails already guarantee traceability (citations exist, extracts are verbatim, no invented
figure). Faithfulness asks the next question: does the cited material actually SUPPORT what the
argument says? Labels:
* soutenu      - every claim of the argument follows from the cited extracts and the facts it uses
* partiel      - the core is supported but the argument overreaches (stronger wording, extra inference)
* non_soutenu  - the extracts / facts do not support the claim, or contradict it

The judge is an LLM (same provider as the agents: a known bias, reported). Its agreement with the
human reviewer on the validated sample is reported next to every judge-based number; until the
sample is validated, results are marked as provisional.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from collections import Counter
from datetime import UTC, datetime
from typing import Literal

from pydantic import BaseModel, ValidationError

from eval.common import git_commit
from src.config import PROJECT_ROOT, get_config, get_settings
from src.llm_cache import CachingChat
from src.logging_setup import setup_logging

EVAL_DIR = PROJECT_ROOT / "eval"
ARGS_FILE = EVAL_DIR / "results" / "agent_arguments.jsonl"
JUDGE_FILE = EVAL_DIR / "results" / "faithfulness_judge.jsonl"
CASSETTE = EVAL_DIR / "cassettes" / "judge_llm.jsonl"
REVIEW_CSV = EVAL_DIR / "review" / "faithfulness_review.csv"
REVIEW_MD = EVAL_DIR / "review" / "faithfulness_review.md"
LABELS = ("soutenu", "partiel", "non_soutenu")
SAMPLE_SIZE = 30
BATCH = 4
SEED = 11

JUDGE_SYSTEM = """Tu évalues la FIDÉLITÉ d'arguments d'une note d'enquête LCB-FT.
Pour chaque argument, tu disposes : de l'affirmation (français), des FAITS chiffrés qu'elle utilise (calculés par
un programme, considérés comme exacts) et des EXTRAITS cités (textes GAFI / UE en anglais, exacts).
Question : les extraits et les faits fournis SOUTIENNENT-ILS ce que dit l'affirmation ?
- "soutenu" : chaque élément de l'affirmation découle des extraits et des faits.
- "partiel" : le cœur est soutenu, mais l'affirmation va plus loin (formulation plus forte, inférence ajoutée,
  indicateur appliqué à un fait qui ne lui correspond qu'en partie).
- "non_soutenu" : les extraits/faits ne soutiennent pas l'affirmation, ou la contredisent.
Pour un argument à décharge, une hypothèse présentée comme telle (« peut correspondre à ») est soutenue si les
faits la rendent plausible ; elle n'a pas à être prouvée.
N'utilise aucune connaissance extérieure. Sois strict.
Réponds uniquement par un objet JSON :
{"items": [{"arg_id": "...", "label": "soutenu|partiel|non_soutenu", "raison": "une phrase"}]}"""


class _Verdict(BaseModel):
    arg_id: str
    label: Literal["soutenu", "partiel", "non_soutenu"]
    raison: str


class _Batch(BaseModel):
    items: list[_Verdict]


def load_jsonl(path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def render(arg: dict) -> str:
    facts = "\n".join(f"  - {e['key']} : {e['value']}" for e in arg["evidence"])
    cits = "\n".join(f"  - [{c['chunk_id']}] « {c['extract']} »" for c in arg["citations"]) or "  (aucun)"
    side = "À CHARGE" if arg["side"] == "charge" else f"À DÉCHARGE (force {arg['strength']})"
    return f"arg_id: {arg['arg_id']} ({side})\nAffirmation : {arg['statement']}\nFaits :\n{facts}\nExtraits :\n{cits}"


def judge(args: argparse.Namespace) -> int:
    from src.llm import GroqChat

    cfg = get_config()
    arguments = load_jsonl(ARGS_FILE)
    llm = (
        CachingChat(CASSETTE, mode="replay", model=get_settings().groq_model or None)
        if args.replay
        else CachingChat(CASSETTE, inner=GroqChat(get_settings(), cfg.llm), mode="record")
    )
    verdicts: dict[str, dict] = {}
    for start in range(0, len(arguments), BATCH):
        batch = arguments[start : start + BATCH]
        user = "\n\n".join(render(a) for a in batch)
        for attempt in range(2):
            raw = llm.complete(
                [{"role": "system", "content": JUDGE_SYSTEM}, {"role": "user", "content": user + "\n" * attempt}],
                json_mode=True,
            )
            try:
                got = {v.arg_id: v for v in _Batch.model_validate_json(raw).items}
                break
            except ValidationError:
                got = {}
        for a in batch:
            v = got.get(a["arg_id"])
            verdicts[a["arg_id"]] = {
                "arg_id": a["arg_id"],
                "label": v.label if v else None,
                "raison": v.raison if v else None,
            }
        print(f"judged {min(start + BATCH, len(arguments))}/{len(arguments)}", flush=True)
    with open(JUDGE_FILE, "w", encoding="utf-8", newline="\n") as f:
        for a in arguments:
            f.write(json.dumps(verdicts[a["arg_id"]], ensure_ascii=False) + "\n")
    print(
        f"Judge labels: {dict(Counter(v['label'] for v in verdicts.values()))} "
        f"-> {JUDGE_FILE.relative_to(PROJECT_ROOT)}"
    )
    export_review(arguments, verdicts)
    return 0


def export_review(arguments: list[dict], verdicts: dict[str, dict]) -> None:
    """Sample stratified by judge label (all doubtful ones first), shuffled so the reviewer is not anchored."""
    rng = random.Random(SEED)
    by_label = {lab: [a for a in arguments if verdicts[a["arg_id"]]["label"] == lab] for lab in LABELS}
    sample = by_label["non_soutenu"] + by_label["partiel"]
    rest = by_label["soutenu"][:]
    rng.shuffle(rest)
    sample = (sample + rest)[:SAMPLE_SIZE]
    rng.shuffle(sample)
    REVIEW_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(REVIEW_CSV, "w", encoding="utf-8-sig", newline="") as f:  # Excel (French locale) friendly
        w = csv.DictWriter(f, fieldnames=["arg_id", "side", "statement", "human_label", "comment"], delimiter=";")
        w.writeheader()
        for a in sample:
            w.writerow(
                {
                    "arg_id": a["arg_id"],
                    "side": a["side"],
                    "statement": a["statement"],
                    "human_label": "",
                    "comment": "",
                }
            )
    md = [
        "# Relecture de la fidélité des arguments\n",
        "Pour chaque argument : lis l'affirmation, les faits et les extraits, puis mets dans `faithfulness_review.csv` "
        "(colonne `human_label`) : `soutenu`, `partiel` ou `non_soutenu`. Le verdict du juge n'est volontairement "
        "pas affiché ici, pour ne pas t'influencer.\n",
    ]
    md += [f"\n---\n\n```\n{render(a)}\n```\n" for a in sample]
    REVIEW_MD.write_text("\n".join(md), encoding="utf-8")
    print(
        f"Review sample ({len(sample)}): {REVIEW_CSV.relative_to(PROJECT_ROOT)} "
        f"and {REVIEW_MD.relative_to(PROJECT_ROOT)}"
    )


def cohen_kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


def report(_: argparse.Namespace) -> int:
    arguments = {a["arg_id"]: a for a in load_jsonl(ARGS_FILE)}
    verdicts = {v["arg_id"]: v for v in load_jsonl(JUDGE_FILE)}
    with open(REVIEW_CSV, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    human = {}
    for r in rows:
        lab = r["human_label"].strip().lower().replace(" ", "_").replace("-", "_")
        if lab:
            if lab not in LABELS:
                print(f"{r['arg_id']}: unknown label {lab!r} (expected {', '.join(LABELS)})")
                return 1
            human[r["arg_id"].strip()] = lab
    pairs = [(human[k], verdicts[k]["label"]) for k in human if verdicts.get(k, {}).get("label")]
    agree = sum(h == j for h, j in pairs)

    def dist(labels: list[str]) -> dict:
        c = Counter(labels)
        n = len(labels)
        return {lab: {"n": c.get(lab, 0), "rate": (c.get(lab, 0) / n) if n else None} for lab in LABELS} | {"n": n}

    judged = [v["label"] for v in verdicts.values() if v["label"]]
    by_side = {
        side: dist([verdicts[k]["label"] for k, a in arguments.items() if a["side"] == side and verdicts[k]["label"]])
        for side in ("charge", "decharge")
    }
    validated = len(human) >= SAMPLE_SIZE
    res = {
        "generated_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "git_commit": git_commit(),
        "status": "validated_sample" if validated else "provisional",
        "n_arguments": len(arguments),
        "judge_all": dist(judged),
        "judge_by_side": by_side,
        "human_sample": dist(list(human.values())),
        "agreement": {
            "n": len(pairs),
            "accuracy": (agree / len(pairs)) if pairs else None,
            "cohen_kappa": cohen_kappa([h for h, _ in pairs], [j for _, j in pairs]),
            "confusion": {f"{h}->{j}": c for (h, j), c in Counter(pairs).items()},
        },
    }
    out = EVAL_DIR / "results"
    (out / "faithfulness.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "faithfulness.md").write_text(to_markdown(res), encoding="utf-8")
    print(to_markdown(res))
    return 0


def _fmt(d: dict, lab: str) -> str:
    v = d[lab]
    return f"{v['n']} ({v['rate']:.0%})" if v["rate"] is not None else "n/a"


def to_markdown(r: dict) -> str:
    ag = r["agreement"]
    lines = []
    if r["status"] != "validated_sample":
        lines.append(
            f"> **Provisional**: {r['human_sample']['n']} of {SAMPLE_SIZE} sampled arguments have been labelled by a "
            "human reviewer. Judge-based numbers are not validated yet.\n"
        )
    acc = f"{ag['accuracy']:.0%}" if ag["accuracy"] is not None else "n/a"
    kappa = f"{ag['cohen_kappa']:.2f}" if ag["cohen_kappa"] is not None else "n/a"
    lines += [
        f"Faithfulness of the {r['n_arguments']} verified arguments (does the cited material support the claim?).\n",
        "| Population | n | soutenu | partiel | non_soutenu |",
        "|---|---|---|---|---|",
        f"| Human-labelled sample | {r['human_sample']['n']} | "
        + " | ".join(_fmt(r["human_sample"], k) for k in LABELS)
        + " |",
        f"| LLM judge, all arguments | {r['judge_all']['n']} | "
        + " | ".join(_fmt(r["judge_all"], k) for k in LABELS)
        + " |",
    ]
    for side, d in r["judge_by_side"].items():
        lines.append(f"| LLM judge, {side} | {d['n']} | " + " | ".join(_fmt(d, k) for k in LABELS) + " |")
    lines.append(
        f"\nJudge vs human on the sample: agreement {acc}, Cohen's kappa {kappa} (n = {ag['n']}). "
        "The judge is the same model family as the agents."
    )
    lines.append(f"\n_Generated by `python -m eval.faithfulness report` on {r['generated_at'][:10]}._")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("judge")
    j.add_argument("--replay", action="store_true")
    sub.add_parser("report")
    args = parser.parse_args(argv)
    setup_logging("WARNING")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    return judge(args) if args.cmd == "judge" else report(args)


if __name__ == "__main__":
    sys.exit(main())
