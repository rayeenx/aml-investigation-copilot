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
from dataclasses import dataclass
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


_TOC_LINE = re.compile(r"\.{4,}\s*\d+\s*$|…{2,}|(\s\d{1,3}){3,}\s*$")
_PAGE_NUMBER = re.compile(r"^\s*(page\s*)?\d{1,3}\s*$", re.IGNORECASE)
_DIGITS = re.compile(r"\d+")
_PRIVATE_USE = re.compile("[-]")
_BULLET_FONTS = ("symbol", "wingding", "courier")
BULLET = "•"
_CONTENTS = re.compile(r"^(table of )?contents$", re.IGNORECASE)
_CAPTION = re.compile(r"^(box|figure|table|chart|graph|case study)\s*\d", re.IGNORECASE)


@dataclass
class _PdfParagraph:
    text: str
    size: float
    bold: bool
    italic: bool
    y0: float
    y1: float
    in_margin: bool

    @property
    def style(self) -> tuple[float, bool]:
        return (self.size, self.italic)

    @property
    def rank(self) -> tuple[float, bool]:
        """Heading level: bigger font first, then upright before italic."""
        return (self.size, not self.italic)


def _line_key(text: str) -> str:
    """Key used to detect running headers/footers (page numbers vary, text does not)."""
    return _DIGITS.sub("#", normalize_ws(text).lower())


def _is_bullet(span: dict) -> bool:
    text = span["text"].strip()
    if not text:
        return False
    if _PRIVATE_USE.fullmatch(text) or text in {BULLET, "▪", "◦", "§"}:
        return True
    # Word exports sub-bullets as a letter "o" in Courier / Wingdings
    return len(text) == 1 and any(f in span["font"].lower() for f in _BULLET_FONTS)


def _read_paragraph(
    block: dict, height: float, margin_ratio: float, size_counter: Counter[float]
) -> _PdfParagraph | None:
    lines: list[str] = []
    sizes: list[float] = []
    bold: list[bool] = []
    italic: list[bool] = []
    for line in block["lines"]:
        spans = [s for s in line["spans"] if s["text"].strip()]
        if not spans:
            continue
        line_size = max(s["size"] for s in spans)
        parts: list[str] = []
        for s in spans:
            if _is_bullet(s):
                parts.append(f"{BULLET} ")
                continue
            if s["size"] < 0.75 * line_size and s["text"].strip().isdigit():
                continue  # superscript footnote call-out ("their use1")
            parts.append(_PRIVATE_USE.sub("", s["text"]))
            size = round(s["size"], 1)
            sizes.append(size)
            bold.append(bool(s["flags"] & 16) or "bold" in s["font"].lower())
            italic.append(bool(s["flags"] & 2) or "italic" in s["font"].lower())
            size_counter[size] += len(s["text"])
        line_text = "".join(parts).strip()
        if line_text:
            lines.append(line_text)
    if not lines or not sizes:
        return None
    y0, y1 = block["bbox"][1], block["bbox"][3]
    return _PdfParagraph(
        text=normalize_ws(_join_lines(lines)),
        size=max(sizes),
        bold=all(bold),
        italic=all(italic),
        y0=y0,
        y1=y1,
        in_margin=y1 <= margin_ratio * height or y0 >= (1 - margin_ratio) * height,
    )


def parse_pdf(
    path: Path,
    doc_id: str,
    header_footer_ratio: float = 0.3,
    margin_ratio: float = 0.1,
    small_print_delta: float = 2.5,
) -> list[Block]:
    """Parse a report PDF into paragraphs with page numbers and a heading path.

    * A paragraph in the top/bottom ``margin_ratio`` of the page whose
      (digit-normalised) text appears on at least ``header_footer_ratio`` of the
      pages is a running header/footer and is dropped.
    * Paragraphs set ``small_print_delta`` points below the body font are
      footnotes and are dropped (their call-out digits are removed too).
    * Headings are detected by font size/weight; consecutive heading lines of
      the same style are one heading, and the section is the heading path
      (e.g. "Red Flag Indicators Related to Anonymity > Case Study 6...").
    """
    import pymupdf  # imported lazily (heavy)

    doc = pymupdf.open(path)
    pages: list[list[_PdfParagraph]] = []
    size_counter: Counter[float] = Counter()
    for page in doc:
        paragraphs = []
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:  # 0 = text; images are skipped
                continue
            para = _read_paragraph(block, page.rect.height, margin_ratio, size_counter)
            if para is not None:
                paragraphs.append(para)
        pages.append(paragraphs)
    n_pages = len(pages)
    doc.close()

    if not size_counter:
        raise NoTextLayerError(
            f"{path.name} has no extractable text ({n_pages} pages of images). It was probably produced with "
            "'Print to PDF' or scanned: download the original PDF file instead."
        )
    body_size = size_counter.most_common(1)[0][0]

    key_pages: Counter[str] = Counter()
    for paragraphs in pages:
        for key in {_line_key(p.text) for p in paragraphs if p.in_margin}:
            key_pages[key] += 1
    min_pages = max(2, int(header_footer_ratio * n_pages))
    repeated = {k for k, c in key_pages.items() if c >= min_pages}

    blocks: list[Block] = []
    # Open headings, outermost first: (paragraph, text, is_caption). A caption
    # ("Box 1.", "Case Study 3.") only covers its own content, so the next
    # heading of any level closes it.
    stack: list[tuple[_PdfParagraph, str, bool]] = []
    last_heading: tuple[int, _PdfParagraph] | None = None  # set when the previous kept item was a heading
    for page_no, paragraphs in enumerate(pages, start=1):
        for para in paragraphs:
            text = para.text
            if not text or _PAGE_NUMBER.match(text) or _TOC_LINE.search(text):
                continue
            if para.in_margin and _line_key(text) in repeated:
                continue
            if _is_heading(text, para.size, para.bold, body_size):
                if _CONTENTS.match(text):
                    stack.clear()  # everything before the table of contents is cover material
                    last_heading = None
                    continue
                continuation = (
                    last_heading is not None
                    and stack
                    and last_heading[0] == page_no
                    and last_heading[1].style == para.style
                    and para.y0 - last_heading[1].y1 < 1.2 * para.size
                )
                if continuation:
                    top = stack[-1]
                    stack[-1] = (top[0], f"{top[1]} {text}", top[2])
                else:
                    while stack and (stack[-1][2] or stack[-1][0].rank <= para.rank):
                        stack.pop()
                    stack.append((para, text, bool(_CAPTION.match(text))))
                last_heading = (page_no, para)
                continue
            last_heading = None
            if para.size <= body_size - small_print_delta:
                continue  # footnotes
            section = " > ".join(t for _, t, _ in stack[-2:]) or "Front matter"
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
    if len(text) > 120 or text.endswith((".", ";", ",")) or text.startswith(BULLET):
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
