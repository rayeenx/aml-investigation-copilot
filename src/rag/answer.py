"""Minimal cited RAG answer (phase 1).

Retrieve passages, ask the LLM to answer using only those passages with
``[chunk_id]`` citations, then check that every cited id was actually
retrieved. The full guard-railed investigation agent comes in phase 4.
"""

from __future__ import annotations

import re

from pydantic import BaseModel

from src.llm import ChatClient
from src.rag.retriever import HybridRetriever
from src.rag.schemas import RetrievedPassage

# chunk ids look like "eu-amlr-2024-1624:art20:1" or "fatf-va-redflags-2020:p12:3"
CITATION = re.compile(r"\[([a-z0-9][a-z0-9\-]*:[A-Za-z0-9]+:\d+)\]")

SYSTEM_PROMPT = """You answer questions about anti-money-laundering typologies and EU AML law.
Rules:
- Use ONLY the passages provided. Do not use outside knowledge.
- After every sentence that states a fact, cite the supporting passage id in square brackets, e.g. [doc:unit:1].
- Only cite ids that appear in the passages.
- If the passages do not answer the question, reply exactly: INSUFFICIENT_SOURCES"""


class CitedAnswer(BaseModel):
    question: str
    answer: str
    cited_ids: list[str]
    invalid_citations: list[str]
    passages: list[RetrievedPassage]
    insufficient: bool


def extract_citations(text: str) -> list[str]:
    seen: dict[str, None] = {}
    for m in CITATION.finditer(text):
        seen.setdefault(m.group(1), None)
    return list(seen)


def format_passages(passages: list[RetrievedPassage]) -> str:
    return "\n\n".join(f"[{p.chunk_id}] ({p.title} - {p.section})\n{p.text}" for p in passages)


def answer_question(
    question: str, retriever: HybridRetriever, llm: ChatClient, top_k: int | None = None
) -> CitedAnswer:
    passages = retriever.search(question, top_k=top_k)
    if not passages:
        return CitedAnswer(
            question=question,
            answer="INSUFFICIENT_SOURCES",
            cited_ids=[],
            invalid_citations=[],
            passages=[],
            insufficient=True,
        )
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Passages:\n\n{format_passages(passages)}\n\nQuestion: {question}"},
    ]
    text = llm.complete(messages).strip()
    cited = extract_citations(text)
    retrieved_ids = {p.chunk_id for p in passages}
    return CitedAnswer(
        question=question,
        answer=text,
        cited_ids=cited,
        invalid_citations=[c for c in cited if c not in retrieved_ids],
        passages=passages,
        insufficient=text.startswith("INSUFFICIENT_SOURCES"),
    )
