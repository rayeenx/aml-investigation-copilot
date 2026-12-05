"""Optional LLM pass: a French one-line summary plus a second opinion on theme / impact.

The rule-based classification is never overwritten; disagreement is stored for a reviewer.
Summaries go through the same number check as the agents (no figure absent from the source
sentence). Results are cached by requirement id and sentence hash, so re-runs cost nothing.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import get_args

from pydantic import BaseModel, ValidationError

from src.agent.audit import sha256_text
from src.agent.guardrails import number_is_supported, numbers_in
from src.llm import ChatClient
from src.regwatch.schemas import THEME_LABELS, Impact, LLMReview, Requirement, Theme

logger = logging.getLogger(__name__)

SYSTEM = f"""Tu es juriste conformité LCB-FT. Pour chaque exigence réglementaire (phrase source en anglais), donne :
- "summary_fr" : une phrase en français, fidèle, sans ajouter de chiffre, de date ou d'article absent de la source ;
- "theme" : un de {list(get_args(Theme))} ;
- "impact" sur une enquête sur transaction suspecte : "fort", "moyen" ou "faible".
Thèmes : {json.dumps(THEME_LABELS, ensure_ascii=False)}
Réponds uniquement par un objet JSON :
{{"items": [{{"req_id": "...", "summary_fr": "...", "theme": "...", "impact": "..."}}]}}"""


class _Item(BaseModel):
    req_id: str
    summary_fr: str
    theme: Theme
    impact: Impact


class _Batch(BaseModel):
    items: list[_Item]


def _cache_key(r: Requirement) -> str:
    return f"{r.req_id}|{sha256_text(r.obligation_en)[:16]}"


def load_cache(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return {(row := json.loads(line))["key"]: row["review"] for line in f if line.strip()}


def review(
    requirements: list[Requirement], llm: ChatClient, cache_path: Path, limit: int, batch_size: int = 5
) -> tuple[int, int]:
    """Review up to ``limit`` high-impact requirements in place. Returns (reviewed, rejected)."""
    cache = load_cache(cache_path)
    todo = [r for r in requirements if r.impact == "fort"][:limit]
    for r in todo:
        if (hit := cache.get(_cache_key(r))) is not None:
            # agreement is recomputed: the rules may have changed since the LLM answered
            agrees = hit["theme"] == r.theme and hit["impact"] == r.impact
            r.llm_review = LLMReview(**{**hit, "agrees_with_rules": agrees})
    pending = [r for r in todo if r.llm_review is None]
    reviewed = len(todo) - len(pending)
    rejected = 0
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    for start in range(0, len(pending), batch_size):
        batch = pending[start : start + batch_size]
        user = "\n\n".join(f"req_id: {r.req_id}\nsource: {r.obligation_en}" for r in batch)
        raw = llm.complete([{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}], json_mode=True)
        try:
            items = {i.req_id: i for i in _Batch.model_validate_json(raw).items}
        except ValidationError as exc:
            logger.warning("LLM batch rejected: %s", exc.error_count())
            rejected += len(batch)
            continue
        for r in batch:
            item = items.get(r.req_id)
            pool = [v for v, _ in numbers_in(r.obligation_en)]
            if item is None or not all(number_is_supported(v, d, pool) for v, d in numbers_in(item.summary_fr)):
                rejected += 1
                continue
            r.llm_review = LLMReview(
                summary_fr=item.summary_fr.strip(),
                theme=item.theme,
                impact=item.impact,
                agrees_with_rules=(item.theme == r.theme and item.impact == r.impact),
                model=getattr(llm, "model", None),
            )
            reviewed += 1
            with open(cache_path, "a", encoding="utf-8") as f:
                f.write(
                    json.dumps({"key": _cache_key(r), "review": r.llm_review.model_dump()}, ensure_ascii=False) + "\n"
                )
    return reviewed, rejected
