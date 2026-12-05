"""FastAPI endpoints with fake services (no network, no model)."""

from __future__ import annotations

import pytest

pytest.importorskip("fastapi")

import json

from src.regwatch.extract import extract_requirements
from tests.test_regwatch import CHUNKS


def test_health_and_examples(client):
    c, _ = client
    assert c.get("/health").json()["status"] == "ok"
    ex = c.get("/transactions/examples").json()
    assert ex and all("tx_id" in e for e in ex)
    assert not any("label" in e or "illicite" in json.dumps(e) for e in ex)  # no ground truth in the examples


def test_risk_endpoint(client):
    c, _ = client
    r = c.get("/transactions/42/risk")
    assert r.status_code == 200 and r.json()["risk"]["tx_id"] == 42


def test_investigation_flow_and_exports(client):
    c, svc = client
    r = c.post("/investigations", json={"tx_id": 42})
    assert r.status_code == 200
    report = r.json()
    run_id = report["provenance"]["run_id"]
    assert report["status"] == "complet" and report["charges"]

    listing = c.get("/investigations").json()
    assert listing[0]["run_id"] == run_id and listing[0]["action"] == report["recommendation"]["action"]
    assert c.get(f"/investigations/{run_id}").json()["tx_id"] == 42
    md = c.get(f"/investigations/{run_id}/report.md")
    assert md.status_code == 200 and "Base réglementaire" in md.text
    pdf = c.get(f"/investigations/{run_id}/report.pdf")
    assert pdf.headers["content-type"] == "application/pdf" and pdf.content[:4] == b"%PDF"
    assert c.get("/investigations/nope").status_code == 404
    v = c.get("/audit/verify").json()
    assert v["ok"] and v["records"] == 1


def test_regwatch_endpoints(client):
    c, svc = client
    assert c.get("/regwatch/dashboard").status_code == 404  # not built yet
    d = svc.cfg.paths.regwatch_dir
    d.mkdir(parents=True)
    from src.agent.corpus import CorpusInfo

    reqs = extract_requirements(CHUNKS, CorpusInfo([]))
    (d / "requirements.jsonl").write_text("".join(r.model_dump_json() + "\n" for r in reqs), encoding="utf-8")
    (d / "dashboard.json").write_text(json.dumps({"requirements_total": len(reqs)}), encoding="utf-8")
    assert c.get("/regwatch/dashboard").json()["requirements_total"] == len(reqs)
    res = c.get("/regwatch/requirements", params={"impact": "fort"}).json()
    assert res["total"] >= 1 and all(r["impact"] == "fort" for r in res["items"])
    assert "non validées" in res["note"]
    assert c.get("/regwatch/requirements", params={"q": "FIU"}).json()["total"] >= 1


def test_ground_truth_only_when_enabled(client):
    c, svc = client
    svc.cfg.demo.reveal_ground_truth = True
    assert c.get("/demo/ground-truth/42").json() == {"tx_id": 42, "label": "licite"}
    svc.cfg.demo.reveal_ground_truth = False
    assert c.get("/demo/ground-truth/42").status_code == 403


def test_errors_are_reported(client):
    c, svc = client

    class Boom:
        def investigate(self, tx_id):
            raise KeyError(tx_id)

    svc.__dict__["investigator"] = Boom()
    assert c.post("/investigations", json={"tx_id": 1}).status_code == 404
    assert c.post("/investigations", json={"tx": 1}).status_code == 422
