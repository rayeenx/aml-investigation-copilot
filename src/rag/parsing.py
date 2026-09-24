"""Parse source documents into structural blocks.

* EUR-Lex XHTML (both the Official Journal layout ``oj-*`` and the consolidated
  layout) -> one block per recital, article and annex, with the chapter/section
  path as ``section``.
* FATF PDFs -> one block per paragraph, with the current heading (detected from
  font size) as ``section`` and the page number. Running headers/footers and
  table-of-contents lines are removed.
"""

from __future__ import annotations

import logging
import re
import warnings
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup, Tag, XMLParsedAsHTMLWarning

from src.rag.schemas import Block

logger = logging.getLogger(__name__)

_WS = re.compile(r"\s+")
_AMEND_MARKER = re.compile(r"[▼►◄]\s*[A-Z]\d*")  # consolidated-text amendment markers (▼M1, ▼B)


def normalize_ws(text: str) -> str:
    return _WS.sub(" ", text.replace("\xa0", " ")).strip()


# --------------------------------------------------------------------------- EUR-Lex

_RECITAL_ID = re.compile(r"^rct_(\d+)$")
_ARTICLE_ID = re.compile(r"^art_(\d+[a-z]*)$")
_ANNEX_ID = re.compile(r"^anx_\s*([IVXLC]+)$")

_ART_TITLE_CLASSES = {"oj-ti-art", "title-article-norm"}
_ART_SUBTITLE_CLASSES = {"oj-sti-art", "stitle-article-norm"}
_HEADING_CLASSES = {"oj-ti-section-1", "oj-ti-section-2", "title-division-1", "title-division-2"}
_ANNEX_TITLE_CLASSES = {"oj-doc-ti", "title-annex-1", "title-annex-2", "oj-ti-grseq-1"}
_NOISE_SELECTORS = [
    "p.modref",  # amendment references in consolidated texts
    "a.oj-note-tag",
    "span.oj-note-tag",
    "p.oj-note",  # footnotes
    "p.footnote",
    "hr",
]


def _classes(el: Tag) -> set[str]:
    return set(el.get("class") or [])


def _strip_noise(soup: BeautifulSoup) -> None:
    for selector in _NOISE_SELECTORS:
        for el in soup.select(selector):
            el.decompose()
    # footnote call-outs in consolidated texts: <a id="src.E0001"><span class="superscript">1</span></a>
    for a in soup.find_all("a", id=re.compile(r"^src\.")):
        a.decompose()


_EMPTY_PARENS = re.compile(r"\(\s*\)")  # left behind by removed footnote call-outs
_SPACE_BEFORE_PUNCT = re.compile(r"\s+([.,;:)’])")


def _text(el: Tag) -> str:
    text = normalize_ws(_EMPTY_PARENS.sub(" ", _AMEND_MARKER.sub(" ", el.get_text(" "))))
    return _SPACE_BEFORE_PUNCT.sub(r"\1", text)


class _HeadingTracker:
    """Keeps the current 'Chapter X - Title > Section Y - Title' path.

    In both EUR-Lex layouts a heading is a pair: a label paragraph ("CHAPTER III",
    "Section 2") followed by a title paragraph with the same or next class.
    """

    def __init__(self) -> None:
        self.chapter = ""
        self.section = ""
        self._pending_label: str | None = None
        self._pending_level: str | None = None

    def feed(self, text: str) -> None:
        upper = text.upper()
        if upper.startswith(("CHAPTER", "TITLE ")):
            self._pending_label, self._pending_level = text, "chapter"
            self.chapter, self.section = text, ""
        elif upper.startswith("SECTION"):
            self._pending_label, self._pending_level = text, "section"
            self.section = text
        elif self._pending_label is not None:
            full = f"{self._pending_label} - {text}"
            if self._pending_level == "chapter":
                self.chapter = full
            else:
                self.section = full
            self._pending_label = None

    @property
    def path(self) -> str:
        return " > ".join(p for p in (self.chapter, self.section) if p)


def parse_eurlex_html(html: str, doc_id: str) -> list[Block]:
    # EUR-Lex serves XHTML; the lenient HTML parser handles both layouts identically
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", XMLParsedAsHTMLWarning)
        soup = BeautifulSoup(html, "lxml")
    _strip_noise(soup)
    headings = _HeadingTracker()
    blocks: list[Block] = []

    for el in soup.find_all(["p", "div"]):
        if el.decomposed:  # titles removed while parsing their article/annex
            continue
        classes = _classes(el)
        el_id = el.get("id") or ""

        if el.name == "p" and classes & _HEADING_CLASSES:
            headings.feed(_text(el))
            continue

        if m := _RECITAL_ID.match(el_id):
            text = _text(el)
            if text:
                blocks.append(Block(doc_id=doc_id, section="Recitals", unit=f"rct{m.group(1)}", text=text))
            continue

        if m := _ARTICLE_ID.match(el_id):
            blocks.extend(_parse_article(el, doc_id, m.group(1), headings.path))
            continue

        if m := _ANNEX_ID.match(el_id):
            blocks.extend(_parse_annex(el, doc_id, m.group(1)))
            headings.chapter = headings.section = ""

    logger.info("Parsed %s: %d blocks from HTML", doc_id, len(blocks))
    return blocks


def _parse_article(el: Tag, doc_id: str, number: str, heading_path: str) -> list[Block]:
    title = subtitle = ""
    for p in el.find_all("p"):
        cls = _classes(p)
        if cls & _ART_TITLE_CLASSES and not title:
            title = _text(p)
            p.decompose()
        elif cls & _ART_SUBTITLE_CLASSES and not subtitle:
            subtitle = _text(p)
            p.decompose()
    title = title or f"Article {number}"
    label = f"{title} - {subtitle}" if subtitle else title
    section = f"{heading_path} > {label}" if heading_path else label
    text = _text(el)
    if not text:
        return []
    return [Block(doc_id=doc_id, section=section, unit=f"art{number}", text=text)]


def _parse_annex(el: Tag, doc_id: str, number: str) -> list[Block]:
    titles: list[str] = []
    for p in el.find_all("p"):
        if _classes(p) & _ANNEX_TITLE_CLASSES:
            titles.append(_text(p))
            p.decompose()
    section = " - ".join(t for t in titles if t) or f"Annex {number}"
    text = _text(el)
    if not text:
        return []
    return [Block(doc_id=doc_id, section=section, unit=f"anx{number}", text=text)]


# --------------------------------------------------------------------------- PDF


class NoTextLayerError(ValueError):
    """The PDF only contains images of pages: passages could not be quoted exactly."""


_TOC_LINE = re.compile(r"\.{4,}\s*\d+\s*$|…{2,}")
_PAGE_NUMBER = re.compile(r"^\s*(page\s*)?\d{1,3}\s*$", re.IGNORECASE)
_DIGITS = re.compile(r"\d+")


def _line_key(text: str) -> str:
    """Key used to detect running headers/footers (page numbers vary, text does not)."""
    return _DIGITS.sub("#", normalize_ws(text).lower())


def parse_pdf(path: Path, doc_id: str, header_footer_ratio: float = 0.3, margin_ratio: float = 0.1) -> list[Block]:
    """``header_footer_ratio``: a paragraph located in the top/bottom ``margin_ratio`` of
    the page whose (digit-normalised) text appears on at least that share of pages is a
    running header/footer and is dropped."""
    import pymupdf  # imported lazily (heavy)

    doc = pymupdf.open(path)
    # per page: (paragraph text, max font size, all bold, in top/bottom margin)
    pages: list[list[tuple[str, float, bool, bool]]] = []
    size_counter: Counter[float] = Counter()

    for page in doc:
        paragraphs = []
        height = page.rect.height
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:  # 0 = text; images are skipped
                continue
            lines, sizes, bold_flags = [], [], []
            for line in block["lines"]:
                spans = [s for s in line["spans"] if s["text"].strip()]
                if not spans:
                    continue
                lines.append("".join(s["text"] for s in spans))
                for s in spans:
                    size = round(s["size"], 1)
                    sizes.append(size)
                    bold_flags.append(bool(s["flags"] & 16) or "bold" in s["font"].lower())
                    size_counter[size] += len(s["text"])
            if lines:
                y0, y1 = block["bbox"][1], block["bbox"][3]
                in_margin = y1 <= margin_ratio * height or y0 >= (1 - margin_ratio) * height
                paragraphs.append((_join_lines(lines), max(sizes), all(bold_flags), in_margin))
        pages.append(paragraphs)
    n_pages = len(pages)
    doc.close()

    if not size_counter:
        raise NoTextLayerError(
            f"{path.name} has no extractable text ({n_pages} pages of images). It was probably produced with "
            "'Print to PDF' or scanned: download the original PDF file instead."
        )

    body_size = size_counter.most_common(1)[0][0] if size_counter else 10.0

    key_pages: Counter[str] = Counter()
    for paragraphs in pages:
        for key in {_line_key(t) for t, _, _, margin in paragraphs if margin}:
            key_pages[key] += 1
    min_pages = max(2, int(header_footer_ratio * n_pages))
    repeated = {k for k, c in key_pages.items() if c >= min_pages}

    blocks: list[Block] = []
    section = "Front matter"
    for page_no, paragraphs in enumerate(pages, start=1):
        for text, size, bold, in_margin in paragraphs:
            text = normalize_ws(text)
            if not text or _PAGE_NUMBER.match(text) or _TOC_LINE.search(text):
                continue
            if in_margin and _line_key(text) in repeated:
                continue
            if _is_heading(text, size, bold, body_size):
                section = text
                continue
            blocks.append(Block(doc_id=doc_id, section=section, unit=f"p{page_no}", text=text, page=page_no))

    logger.info("Parsed %s: %d blocks from %d PDF pages (body font %.1f)", doc_id, len(blocks), n_pages, body_size)
    return blocks


def _join_lines(lines: list[str]) -> str:
    out = ""
    for line in lines:
        line = line.strip()
        if out.endswith("-") and line[:1].islower():  # de-hyphenate "launder-\ning"
            out = out[:-1] + line
        else:
            out = f"{out} {line}" if out else line
    return out


def _is_heading(text: str, size: float, bold: bool, body_size: float) -> bool:
    if len(text) > 120 or text.endswith((".", ";", ",")):
        return False
    if not re.search(r"[A-Za-z]", text):
        return False
    return size >= body_size + 1.5 or (bold and len(text) < 90 and size >= body_size)


# --------------------------------------------------------------------------- dispatch


def parse_document(path: Path, doc_id: str, fmt: str) -> list[Block]:
    if fmt == "pdf":
        return parse_pdf(path, doc_id)
    if fmt == "html":
        return parse_eurlex_html(path.read_text(encoding="utf-8"), doc_id)
    raise ValueError(f"Unsupported format: {fmt}")
