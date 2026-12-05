"""Streamlit pages run headless (AppTest) against the API test client: no server, no network, no model."""

from __future__ import annotations

import pytest

pytest.importorskip("streamlit")

import json

import httpx
from streamlit.testing.v1 import AppTest

from src.agent.corpus import CorpusInfo
from src.config import PROJECT_ROOT
from src.regwatch.dashboard import build_dashboard
from src.regwatch.extract import extract_deadlines, extract_requirements
from tests.test_regwatch import CHUNKS

APP = str(PROJECT_ROOT / "ui" / "streamlit_app.py")


@pytest.fixture
def ui(client, monkeypatch):
    tc, svc = client
    d = svc.cfg.paths.regwatch_dir
    d.mkdir(parents=True, exist_ok=True)
    reqs = extract_requirements(CHUNKS, CorpusInfo([]))
    (d / "requirements.jsonl").write_text("".join(r.model_dump_json() + "\n" for r in reqs), encoding="utf-8")
    dash = build_dashboard(reqs, extract_deadlines(CHUNKS, CorpusInfo([])), [])
    (d / "dashboard.json").write_text(dash.model_dump_json(), encoding="utf-8")

    def request(method, url, timeout=None, **kw):
        return tc.request(method, url.replace("http://localhost:8000", ""), **kw)

    monkeypatch.setattr(httpx, "request", request)
    return tc


def run(page: str | None = None) -> AppTest:
    at = AppTest.from_file(APP, default_timeout=60)
    at.run()
    if page:
        at.sidebar.radio[0].set_value(page).run()
    return at


@pytest.mark.parametrize("page", ["Enquête", "Historique et audit", "Veille réglementaire", "Évaluation"])
def test_every_page_renders(ui, page):
    at = run(page)
    assert not at.exception and not at.error


def test_investigation_page_end_to_end(ui):
    at = run()
    at.button[1].click().run()  # "Lancer l'enquête complète"
    assert not at.exception and not at.error
    subheaders = [s.value for s in at.subheader]
    assert "Base réglementaire" in subheaders and any(s.startswith("Arguments à charge") for s in subheaders)


def test_regwatch_page_shows_the_disclaimer(ui):
    at = run("Veille réglementaire")
    assert any("non validée par un juriste" in w.value for w in at.warning)


def test_examples_never_carry_labels(ui):
    ex = ui.get("/transactions/examples").json()
    assert "illicite" not in json.dumps(ex) and "licite" not in json.dumps(ex)
