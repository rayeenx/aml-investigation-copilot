from __future__ import annotations

from pathlib import Path

import pytest

from src.rag.parsing import parse_eurlex_html, parse_pdf

OJ_HTML = """<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml"><body>
<div class="eli-subdivision" id="rct_1"><table><tr><td><p class="oj-normal">(1)</p></td>
<td><p class="oj-normal">Flows of illicit money (<a class="oj-note-tag" href="#n2">2</a>) can damage the integrity of the financial system.</p></td></tr></table></div>
<div id="cpt_III">
  <p class="oj-ti-section-1">CHAPTER III</p>
  <div class="eli-title"><p class="oj-ti-section-2">CUSTOMER DUE DILIGENCE</p></div>
  <div class="eli-subdivision" id="art_20">
    <p class="oj-ti-art">Article 20</p>
    <div class="eli-title" id="art_20.tit_1"><p class="oj-sti-art">Customer due diligence measures</p></div>
    <p class="oj-normal">1. Obliged entities shall identify the customer<a class="oj-note-tag" href="#n1">(<span class="oj-super">1</span>)</a>.</p>
  </div>
</div>
<p class="oj-note">(1) A footnote that must be dropped.</p>
<div class="eli-container" id="anx_&#160;III">
  <p class="oj-doc-ti">ANNEX III</p>
  <p class="oj-doc-ti">Factors of potentially higher risk</p>
  <p class="oj-normal">(a) transactions related to anonymity-enhancing coins;</p>
</div>
</body></html>"""

CONSOLIDATED_HTML = """<html><body>
<p class="title-division-1">CHAPTER II</p><p class="title-division-2">CUSTOMER DUE DILIGENCE</p>
<p class="title-division-1">SECTION 3</p><p class="title-division-2">Enhanced customer due diligence</p>
<div class="eli-subdivision" id="art_18a">
  <p class="title-article-norm">Article 18a</p>
  <p class="modref"><a href="#">&#9660;M1</a></p>
  <div class="norm"><span class="no-parag">1.  </span>
  <div class="norm inline-element">With respect to high-risk third countries, Member States shall require enhanced measures<a id="src.E0001"><span class="superscript">1</span></a>.</div></div>
</div>
</body></html>"""


def test_oj_layout_recitals_articles_annexes():
    blocks = parse_eurlex_html(OJ_HTML, "eu-test")
    by_unit = {b.unit: b for b in blocks}
    assert set(by_unit) == {"rct1", "art20", "anxIII"}

    art = by_unit["art20"]
    assert art.section == "CHAPTER III - CUSTOMER DUE DILIGENCE > Article 20 - Customer due diligence measures"
    assert art.text == "1. Obliged entities shall identify the customer."
    assert "footnote" not in " ".join(b.text for b in blocks)

    assert by_unit["rct1"].section == "Recitals"
    assert by_unit["rct1"].text == "(1) Flows of illicit money can damage the integrity of the financial system."
    assert by_unit["anxIII"].section == "ANNEX III - Factors of potentially higher risk"
    assert "anonymity-enhancing" in by_unit["anxIII"].text


def test_consolidated_layout_strips_amendment_markers():
    [block] = parse_eurlex_html(CONSOLIDATED_HTML, "eu-cons")
    assert block.unit == "art18a"
    assert block.section == (
        "CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 18a"
    )
    assert "M1" not in block.text and "▼" not in block.text
    assert block.text.endswith("enhanced measures.")


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    pymupdf = pytest.importorskip("pymupdf")
    doc = pymupdf.open()
    for i in range(1, 5):
        page = doc.new_page()
        page.insert_text((72, 40), "FATF REPORT | VIRTUAL ASSETS", fontsize=8)  # running header
        if i == 2:
            page.insert_text((72, 100), "Red flags related to transactions", fontsize=16)
        page.insert_text((72, 140), f"Paragraph on page {i} about structuring and mixers.", fontsize=10)
        page.insert_text((72, 160), f"Second paragraph of page {i} with more body text here.", fontsize=10)
        page.insert_text((72, 800), f"{i}", fontsize=8)  # page number
    path = tmp_path / "sample.pdf"
    doc.save(path)
    doc.close()
    return path


def test_pdf_headings_pages_and_header_removal(sample_pdf: Path):
    blocks = parse_pdf(sample_pdf, "fatf-test")
    texts = " ".join(b.text for b in blocks)
    assert "FATF REPORT" not in texts
    assert "Red flags related to transactions" not in texts  # heading becomes the section, not body text

    page1 = [b for b in blocks if b.page == 1]
    page3 = [b for b in blocks if b.page == 3]
    assert page1 and page1[0].section == "Front matter"
    assert page3 and page3[0].section == "Red flags related to transactions"
    assert all(b.unit == f"p{b.page}" for b in blocks)


def test_pdf_without_text_layer_is_rejected(tmp_path: Path):
    pymupdf = pytest.importorskip("pymupdf")
    from src.rag.parsing import NoTextLayerError

    doc = pymupdf.open()
    page = doc.new_page()
    page.draw_rect(pymupdf.Rect(50, 50, 200, 200), fill=(0.5, 0.5, 0.5))  # graphics only, like a printed image
    path = tmp_path / "printed.pdf"
    doc.save(path)
    doc.close()
    with pytest.raises(NoTextLayerError, match="Print to PDF"):
        parse_pdf(path, "printed")
