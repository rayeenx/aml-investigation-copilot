"""Human review of the draft test set.

    python -m eval.review export     # writes eval/review/testset_review.md + testset_review.csv
    python -m eval.review apply      # reads the filled CSV, writes eval/testset.jsonl

The Markdown file shows, for each question, the full text of every expected
passage and the top passages of the ``hybrid`` run that are NOT labelled, so
the reviewer can spot both wrong labels and missing ones.

In the CSV the reviewer fills, for each row:
* ``verdict``: OK (labels correct), EDIT (replace them by ``corrected_chunk_ids``) or DROP
* ``corrected_chunk_ids``: ids separated by ";" (only for EDIT)
* ``comment``: free text

Only rows with a verdict become ``validated`` / ``rejected``; the others stay ``draft``.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from eval.testset import ExpectedPassage, TestItem, load_testset, save_testset, status_summary
from src.config import PROJECT_ROOT, get_config
from src.rag.index import CHUNKS_FILE, read_chunks
from src.rag.schemas import Chunk

EVAL_DIR = PROJECT_ROOT / "eval"
REVIEW_DIR = EVAL_DIR / "review"
DRAFT = EVAL_DIR / "testset.draft.jsonl"
VALIDATED = EVAL_DIR / "testset.jsonl"
CSV_FILE = REVIEW_DIR / "testset_review.csv"
MD_FILE = REVIEW_DIR / "testset_review.md"
FIELDS = ["qid", "style", "question", "expected_chunk_ids", "verdict", "corrected_chunk_ids", "comment"]
VERDICTS = {"OK", "EDIT", "DROP"}


def _hybrid_rankings(results_file: Path) -> dict[str, list[str]]:
    if not results_file.exists():
        return {}
    results = json.loads(results_file.read_text(encoding="utf-8"))
    return {r["qid"]: r["ranked"] for r in results["modes"]["hybrid"]["per_item"]}


def export(items: list[TestItem], chunks: dict[str, Chunk], rankings: dict[str, list[str]], n_other: int = 5) -> None:
    REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    md = [
        "# Relecture du jeu de test (brouillon)\n",
        "Pour chaque question : les passages **attendus** (texte complet) puis les autres passages bien classés par "
        "le mode `hybrid`, pour repérer un passage pertinent oublié. Reporte ton verdict dans "
        "`testset_review.csv`.\n",
    ]
    for item in items:
        md.append(f"\n---\n\n## {item.qid} · {item.category} · {item.style}\n\n**{item.question}**\n")
        if item.notes:
            md.append(f"\n_Note : {item.notes}_\n")
        if not item.answerable:
            md.append(
                "\nQuestion **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage "
                "ci-dessous n'y répond.\n"
            )
        for exp in item.expected:
            c = chunks[exp.chunk_id]
            md.append(f"\n**Attendu** `{c.chunk_id}` — {c.section}\n\n> {c.text}\n")
        others = [cid for cid in rankings.get(item.qid, []) if cid not in item.relevant_ids][:n_other]
        if others:
            md.append("\n<details><summary>Autres passages bien classés (non étiquetés)</summary>\n")
            for cid in others:
                c = chunks[cid]
                md.append(f"\n- `{cid}` — {c.section}<br>{c.text[:400]}…\n")
            md.append("\n</details>\n")
    MD_FILE.write_text("\n".join(md), encoding="utf-8")

    # utf-8-sig + ";" so that Excel (French locale) opens it correctly
    with open(CSV_FILE, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, delimiter=";")
        writer.writeheader()
        for item in items:
            writer.writerow(
                {
                    "qid": item.qid,
                    "style": item.style,
                    "question": item.question,
                    "expected_chunk_ids": "; ".join(e.chunk_id for e in item.expected),
                    "verdict": "",
                    "corrected_chunk_ids": "",
                    "comment": "",
                }
            )


def read_review(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def apply_review(items: list[TestItem], rows: list[dict[str, str]], chunks: dict[str, Chunk]) -> list[TestItem]:
    """Return a copy of ``items`` with the reviewer's verdicts applied. Raises on invalid input."""
    by_qid = {r["qid"].strip(): r for r in rows}
    out = []
    for item in items:
        row = by_qid.get(item.qid)
        verdict = (row or {}).get("verdict", "").strip().upper()
        new = item.model_copy(deep=True)
        if not verdict:
            out.append(new)
            continue
        if verdict not in VERDICTS:
            raise ValueError(f"{item.qid}: unknown verdict {verdict!r} (expected OK, EDIT or DROP)")
        comment = row.get("comment", "").strip()
        if verdict == "DROP":
            new.status = "rejected"
        elif verdict == "OK":
            new.status = "validated"
        else:
            ids = [i.strip() for i in row.get("corrected_chunk_ids", "").split(";") if i.strip()]
            unknown = [i for i in ids if i not in chunks]
            if unknown:
                raise ValueError(f"{item.qid}: unknown chunk ids {unknown}")
            if item.answerable and not ids:
                raise ValueError(f"{item.qid}: EDIT on an answerable question needs corrected_chunk_ids")
            kept = {e.chunk_id: e for e in item.expected}
            new.expected = [kept.get(i) or ExpectedPassage(chunk_id=i, evidence=chunks[i].text[:120]) for i in ids]
            new.answerable = bool(ids)
            new.status = "validated"
        if comment:
            new.notes = f"{new.notes} | reviewer: {comment}".strip(" |")
        out.append(new)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["export", "apply"])
    args = parser.parse_args(argv)

    cfg = get_config()
    chunks = {c.chunk_id: c for c in read_chunks(cfg.paths.index_dir / CHUNKS_FILE)}
    items = load_testset(DRAFT)
    if args.action == "export":
        export(items, chunks, _hybrid_rankings(EVAL_DIR / "results" / "retrieval_draft.json"))
        print(f"Wrote {MD_FILE.relative_to(PROJECT_ROOT)} and {CSV_FILE.relative_to(PROJECT_ROOT)}")
        return 0
    if not CSV_FILE.exists():
        print(f"{CSV_FILE} not found; run export first")
        return 1
    reviewed = apply_review(items, read_review(CSV_FILE), chunks)
    save_testset(reviewed, VALIDATED)
    print(f"Wrote {VALIDATED.relative_to(PROJECT_ROOT)}: {status_summary(reviewed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
