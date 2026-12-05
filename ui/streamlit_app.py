"""Streamlit interface of the AML Investigation Copilot (talks to the FastAPI service over HTTP only).

streamlit run ui/streamlit_app.py          # API_URL defaults to http://localhost:8000
"""

from __future__ import annotations

import os

import httpx
import pandas as pd
import streamlit as st

API_URL = os.environ.get("API_URL", "http://localhost:8000").rstrip("/")
ACTION_FR = {
    "classer": "Classer",
    "escalader": "Escalader pour revue approfondie",
    "declaration_de_soupcon_a_etudier": "Déclaration de soupçon à étudier",
    None: "Aucune (revue manuelle)",
}
CONF_COLOR = {"faible": "red", "moyen": "orange", "eleve": "green"}
STRENGTH_ICON = {"forte": "🟥", "moyenne": "🟧", "faible": "🟨"}

st.set_page_config(page_title="AML Investigation Copilot", page_icon="🔎", layout="wide")


# ------------------------------------------------------------------ API helpers
def api(method: str, path: str, timeout: float = 30, **kw):
    try:
        r = httpx.request(method, f"{API_URL}{path}", timeout=timeout, **kw)
    except httpx.HTTPError as exc:
        st.error(f"API injoignable ({API_URL}) : {exc}")
        st.stop()
    if r.status_code >= 400:
        detail = r.json().get("detail") if "json" in r.headers.get("content-type", "") else r.text
        st.error(f"Erreur {r.status_code} : {detail}")
        return None
    return r


@st.cache_data(ttl=60)
def get_json(path: str):
    r = api("GET", path)
    return r.json() if r is not None else None


# ------------------------------------------------------------------ report rendering
def render_risk(rr: dict) -> None:
    r, g = rr["risk"], rr["graph"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Score LightGBM", f"{r['score']:.4f}")
    c2.metric("Percentile (entraînement)", f"{r['score_percentile_train']:.1f} %")
    c3.metric("Pas de temps", f"{r['time_step']} ({r['period']})")
    c4.metric("Part SHAP transaction / voisinage", f"{r['local_share']:.0%} / {r['neighbourhood_share']:.0%}")
    if r["after_drift"]:
        st.warning("Période de dérive (pas de temps 43 et suivants) : le score n'est pas fiable.")
    shap = pd.DataFrame(r["top_contributions"]).set_index("feature")
    st.caption("Contributions SHAP (log-odds ; positif = vers « illicite ») — caractéristiques anonymes")
    st.bar_chart(shap["shap"])
    st.caption(
        f"Graphe : {g['in_degree']} source(s), {g['out_degree']} destination(s), "
        f"{g['n_high_risk_counterparties']} contrepartie(s) à score élevé, chaîne de transit {g['chain_length']}"
    )
    for b in rr["behaviour"]:
        st.markdown(f"- {b['statement_fr']}")


def render_citations(cits: list[dict]) -> None:
    for c in cits:
        link = f" — [source]({c['url']})" if c.get("url") else ""
        st.markdown(f"> « {c['extract']} »  \n> *{c['publisher']}, {c['reference']}* `{c['chunk_id']}`{link}")


def render_report(rep: dict) -> None:
    reco, conf = rep["recommendation"], rep["confidence"]
    st.info(rep["disclaimer"])
    if rep.get("drift_warning"):
        st.error(rep["drift_warning"])
    c1, c2, c3 = st.columns(3)
    c1.metric("Statut", "Complet" if rep["status"] == "complet" else "Refus : sources insuffisantes")
    c2.metric("Suggestion de priorisation", ACTION_FR.get(reco["action"], reco["action"]), help=f"Règle {reco['rule']}")
    c3.markdown(f"**Confiance du rapport**  \n:{CONF_COLOR[conf['level']]}[**{conf['level']}**]")
    st.subheader("Synthèse")
    st.write(rep["summary"])
    for label, key in (("Agent à charge", "prosecution_synthesis"), ("Red Team", "red_team_synthesis")):
        if rep.get(key):
            st.caption(f"{label} : {rep[key]}")

    left, right = st.columns(2)
    with left:
        st.subheader(f"Arguments à charge ({len(rep['charges'])})")
        for i, a in enumerate(rep["charges"], 1):
            with st.expander(f"C{i}. {a['statement'][:110]}…", expanded=i == 1):
                st.write(a["statement"])
                st.caption("Faits : " + " ; ".join(f"`{f['key']}` = {f['value']}" for f in a["evidence"]))
                render_citations(a["citations"])
    with right:
        st.subheader(f"Arguments à décharge — Red Team ({len(rep['discharges'])})")
        for i, a in enumerate(rep["discharges"], 1):
            with st.expander(f"{STRENGTH_ICON[a['strength']]} D{i} ({a['strength']}). {a['statement'][:90]}…"):
                st.write(a["statement"])
                st.caption("Preuves : " + " ; ".join(f"`{f['key']}` = {f['value']}" for f in a["evidence"]))
                render_citations(a["citations"])

    st.subheader("Suggestion de priorisation et confiance")
    st.write(f"**{reco['intitule']}** — règle {reco['rule']}. {reco['rationale']}")
    for reason in conf["reasons"]:
        st.markdown(f"- {reason}")
    st.caption("Calculées par des règles fixes (config.yaml), jamais par le modèle de langage.")

    st.subheader("Base réglementaire")
    if rep["regulatory_basis"]:
        st.dataframe(
            pd.DataFrame(
                [
                    {
                        "Source": r["publisher"],
                        "Texte": r["document"],
                        "Référence": r["reference"],
                        "Cité pour": " + ".join(r["cited_by"]),
                        "Recommandations GAFI": ", ".join(r["fatf_recommendations"]),
                        "Lien": r["url"],
                    }
                    for r in rep["regulatory_basis"]
                ]
            ),
            column_config={"Lien": st.column_config.LinkColumn("Lien", display_text="ouvrir")},
            hide_index=True,
            width="stretch",
        )
    else:
        st.write("Aucune source citée.")

    with st.expander("Limites et avertissements"):
        for x in rep["limitations"]:
            st.markdown(f"- {x}")
    with st.expander(f"Contrôles automatiques ({len(rep['guardrails'])} événement(s))"):
        if rep["guardrails"]:
            st.dataframe(pd.DataFrame(rep["guardrails"]), hide_index=True, width="stretch")
        else:
            st.write("Toutes les citations, chiffres et références ont été vérifiés sans rejet.")
    p = rep["provenance"]
    st.caption(
        f"Analyse `{p['run_id']}` · {p['generated_at']} · LLM {p['llm_model']} · commit {p['git_commit']} · "
        f"journal d'audit chaîné SHA-256"
    )
    d1, d2 = st.columns(2)
    md = api("GET", f"/investigations/{p['run_id']}/report.md")
    pdf = api("GET", f"/investigations/{p['run_id']}/report.pdf")
    if md is not None:
        d1.download_button("Télécharger (Markdown)", md.text, f"enquete_{rep['tx_id']}.md", "text/markdown")
    if pdf is not None:
        d2.download_button("Télécharger (PDF)", pdf.content, f"enquete_{rep['tx_id']}.pdf", "application/pdf")


# ------------------------------------------------------------------ pages
def page_investigation() -> None:
    st.header("Enquête sur une transaction")
    examples = get_json("/transactions/examples") or []
    options = {f"{e['tx_id']} — {e['note']}": e["tx_id"] for e in examples}
    choice = st.selectbox("Exemple", ["(saisie libre)", *options])
    default = options.get(choice, 70328739)
    tx_id = int(st.number_input("Identifiant de transaction Elliptic", value=default, step=1, format="%d"))

    c1, c2 = st.columns(2)
    if c1.button("Aperçu du risque (sans LLM)"):
        r = api("GET", f"/transactions/{tx_id}/risk")
        if r is not None:
            st.session_state["risk"] = r.json()
            st.session_state.pop("report", None)
    if c2.button("Lancer l'enquête complète", type="primary"):
        with st.spinner("Agents à charge et Red Team en cours (jusqu'à 2 minutes avec le quota Groq)…"):
            r = api("POST", "/investigations", json={"tx_id": tx_id}, timeout=600)
        if r is not None:
            st.session_state["report"] = r.json()
            st.session_state.pop("risk", None)
            st.session_state.pop("truth", None)
            get_json.clear()

    if "risk" in st.session_state:
        render_risk(st.session_state["risk"])
    if "report" in st.session_state:
        rep = st.session_state["report"]
        render_report(rep)
        with st.expander("Démo : révéler la vérité terrain Elliptic"):
            st.caption("Jamais transmise aux agents : elle ne sert qu'à juger le rapport a posteriori.")
            if st.button("Révéler"):
                r = api("GET", f"/demo/ground-truth/{rep['tx_id']}")
                if r is not None:
                    st.session_state["truth"] = r.json()["label"]
            if "truth" in st.session_state:
                st.write(f"Étiquette Elliptic : **{st.session_state['truth']}**")


def page_history() -> None:
    st.header("Historique et journal d'audit")
    v = get_json("/audit/verify")
    if v:
        (st.success if v["ok"] else st.error)(f"Journal d'audit : {v['message']}")
    rows = get_json("/investigations?limit=200") or []
    if not rows:
        st.write("Aucune enquête pour l'instant.")
        return
    df = pd.DataFrame(rows)
    df["action"] = df["action"].map(lambda a: ACTION_FR.get(a, a))
    st.dataframe(df, hide_index=True, width="stretch")
    run_id = st.selectbox("Ouvrir un rapport", [r["run_id"] for r in rows], format_func=lambda x: f"{x[:8]}…")
    if st.button("Afficher"):
        r = api("GET", f"/investigations/{run_id}")
        if r is not None:
            render_report(r.json())


def page_regwatch() -> None:
    st.header("Veille réglementaire")
    st.warning(
        "Veille réglementaire **extraite par règles, non validée par un juriste** : un outil de repérage, pas une base "
        "juridique. Chaque exigence garde sa phrase source mot pour mot et sa référence, pour vérification."
    )
    d = get_json("/regwatch/dashboard")
    if not d:
        return
    themes, steps = d["labels"]["themes"], d["labels"]["steps"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Phrases repérées", d["requirements_total"])
    c2.metric("Impact « fort » (règles)", d["by_impact"].get("fort", 0))
    c3.metric("Enquêtes suivies", d["investigations_total"])
    c4.metric("Actions à suivre", len(d["actions"]))

    st.subheader("Alertes")
    icon = {"critique": "🔴", "attention": "🟠", "info": "🔵"}
    for a in d["alerts"]:
        st.markdown(f"{icon[a['severity']]} **{a['title']}** — {a['detail'][:300]}")

    st.subheader("Actions à suivre")
    all_reqs = {r["req_id"]: r for r in (get_json("/regwatch/requirements?limit=2000") or {}).get("items", [])}
    for act in d["actions"]:
        with st.expander(
            f"Transaction {act['tx_id']} — {act['suggested_action']}" + (" (dérive)" if act["drift"] else "")
        ):
            st.write("Étapes concernées : " + ", ".join(steps[s] for s in act["steps"]))
            for rid in act["requirements"]:
                if req := all_reqs.get(rid):
                    st.markdown(f"- *{req['document'][:60]}, {req['reference']}* — « {req['obligation_en'][:250]} »")

    st.subheader("Thème × impact")
    matrix = pd.DataFrame(d["theme_impact_matrix"]).T
    matrix.index = [themes[t] for t in matrix.index]
    st.dataframe(matrix, width="stretch")
    st.subheader("Dates d'application")
    st.dataframe(
        pd.DataFrame(d["deadlines"])[["date_fr", "document", "reference", "scope", "in_force"]], hide_index=True
    )

    st.subheader("Explorer les exigences")
    f1, f2, f3 = st.columns(3)
    theme = f1.selectbox("Thème", ["(tous)", *themes], format_func=lambda t: themes.get(t, t))
    impact = f2.selectbox("Impact", ["(tous)", "fort", "moyen", "faible"])
    q = f3.text_input("Recherche (texte anglais)")
    params = {"limit": 200}
    if theme != "(tous)":
        params["theme"] = theme
    if impact != "(tous)":
        params["impact"] = impact
    if q:
        params["q"] = q
    r = api("GET", "/regwatch/requirements", params=params)
    if r is not None:
        res = r.json()
        st.caption(f"{res['total']} phrase(s) — {res['note']}")
        if res["items"]:
            st.dataframe(
                pd.DataFrame(res["items"])[
                    ["reference", "document", "subject", "theme", "impact", "obligation_en", "impact_rule", "url"]
                ],
                column_config={"url": st.column_config.LinkColumn("Lien", display_text="ouvrir")},
                hide_index=True,
                width="stretch",
            )


def page_evaluation() -> None:
    st.header("Évaluation")
    st.caption("Tableaux écrits uniquement par les scripts d'évaluation (eval/results/*.md).")
    titles = {
        "retrieval": "Recherche (jeu de test validé à la main)",
        "risk_model": "Modèle de risque (découpage temporel)",
        "agent_eval": "Agents (30 transactions stratifiées)",
        "faithfulness": "Fidélité des arguments",
    }
    for name, md in (get_json("/evaluation") or {}).items():
        with st.expander(titles.get(name, name), expanded=name == "agent_eval"):
            st.markdown(md)


st.sidebar.title("🔎 AML Investigation Copilot")
st.sidebar.caption("Aide à l'enquête LCB-FT. L'outil assiste l'analyste et ne décide jamais.")
page = st.sidebar.radio("Page", ["Enquête", "Historique et audit", "Veille réglementaire", "Évaluation"])
health = get_json("/health")
if health:
    st.sidebar.caption(" · ".join(f"{k} {'✅' if v else '❌'}" for k, v in health.items() if k != "status"))
{
    "Enquête": page_investigation,
    "Historique et audit": page_history,
    "Veille réglementaire": page_regwatch,
    "Évaluation": page_evaluation,
}[page]()
