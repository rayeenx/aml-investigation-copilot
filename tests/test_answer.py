from __future__ import annotations

import pytest

from src.rag.answer import answer_question, extract_citations, malformed_citations, normalize_citations
from src.rag.retriever import HybridRetriever
from tests.conftest import FakeEncoder, OverlapReranker


class ScriptedLLM:
    def __init__(self, reply: str) -> None:
        self.reply = reply
        self.messages = None

    def complete(self, messages):
        self.messages = messages
        return self.reply


@pytest.fixture
def retriever(vector_index, retrieval_cfg):
    return HybridRetriever(vector_index, FakeEncoder(), OverlapReranker(), retrieval_cfg)


def test_extract_citations_dedup_and_format():
    text = "A [eu-amlr-2024-1624:art20:1]. B [fatf-va-redflags-2020:p12:3] [eu-amlr-2024-1624:art20:1] [not a citation]"
    assert extract_citations(text) == ["eu-amlr-2024-1624:art20:1", "fatf-va-redflags-2020:p12:3"]
    assert extract_citations("[eu-amlr:anxIII:2]") == ["eu-amlr:anxIII:2"]


def test_valid_citations_and_prompt_contains_passages(retriever):
    llm = ScriptedLLM("Peeling chains move funds through new addresses [d:art3:1].")
    res = answer_question("peeling chain addresses", retriever, llm)
    assert res.cited_ids == ["d:art3:1"]
    assert res.invalid_citations == []
    assert not res.insufficient
    assert "[d:art3:1]" in llm.messages[1]["content"]


def test_hallucinated_citation_is_flagged(retriever):
    res = answer_question("peeling chain addresses", retriever, ScriptedLLM("Claim [d:art99:1]."))
    assert res.invalid_citations == ["d:art99:1"]


def test_typographic_hyphens_are_normalised():
    # Real gpt-oss output: non-breaking hyphens U+2011 inside the id
    text = "Claim [eu‑tfr‑2023‑1113:art14:3]; other [eu-amlr-2024-1624 : art40 : 1]."
    assert extract_citations(text) == ["eu-tfr-2023-1113:art14:3", "eu-amlr-2024-1624:art40:1"]
    assert "[eu-tfr-2023-1113:art14:3]" in normalize_citations(text)


def test_malformed_citation_is_flagged_not_ignored(retriever):
    llm = ScriptedLLM("Peeling chains move funds [d:art3:1]. Another claim [source: Article 3].")
    res = answer_question("peeling chain addresses", retriever, llm)
    assert res.cited_ids == ["d:art3:1"]
    assert res.invalid_citations == ["[source:Article3]"]
    assert malformed_citations("No citation attempt here (a) [1].") == []


def test_answer_text_uses_canonical_ids(retriever):
    res = answer_question("peeling chain", retriever, ScriptedLLM("Fact [d‑art3:1]... Fact [d:art3:1]."))
    assert "[d:art3:1]" in res.answer and "‑" not in res.answer


def test_insufficient_sources(retriever):
    res = answer_question("peeling chain", retriever, ScriptedLLM("INSUFFICIENT_SOURCES"))
    assert res.insufficient


def test_grouped_citations_are_split():
    text = "Measures apply [eu-amld-2015-849:art19a:1; eu-amlr-2024-1624:art40:1]."
    assert normalize_citations(text) == "Measures apply [eu-amld-2015-849:art19a:1][eu-amlr-2024-1624:art40:1]."
    assert extract_citations(text) == ["eu-amld-2015-849:art19a:1", "eu-amlr-2024-1624:art40:1"]
    assert malformed_citations(text) == []
    # one bad part makes the whole group malformed
    assert malformed_citations("[d:art3:1; see annex]") == ["[d:art3:1;seeannex]"]


def test_lenticular_brackets_are_recognised():
    # Real gpt-oss output uses its native 【...】 citation brackets
    text = "Mixers are a red flag【fatf-va-redflags-2020:p11:3】."
    assert extract_citations(text) == ["fatf-va-redflags-2020:p11:3"]
    assert normalize_citations(text) == "Mixers are a red flag[fatf-va-redflags-2020:p11:3]."


def test_answer_without_any_citation_is_flagged(retriever):
    res = answer_question("peeling chain", retriever, ScriptedLLM("Peeling chains are common."))
    assert res.uncited
    assert not answer_question("peeling chain", retriever, ScriptedLLM("INSUFFICIENT_SOURCES")).uncited
