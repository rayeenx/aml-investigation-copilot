"""Export an ``InvestigationReport`` as a French Markdown or PDF document for a compliance officer."""

from __future__ import annotations

import html
from pathlib import Path

from src.agent.schemas import InvestigationReport


def _short(text: str, limit: int = 320) -> str:
    """Display only: the full verified extract stays in the JSON report and the audit log."""
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


_STATUS = {"complet": "Complet", "refus_sources_insuffisantes": "Refus — sources insuffisantes"}
_CONF = {"faible": "Faible", "moyen": "Moyen", "eleve": "Élevé"}
_STRENGTH = {"faible": "Faible", "moyenne": "Moyenne", "forte": "Forte"}
_PERIOD = {"train": "entraînement", "validation": "validation", "test": "test"}
_OUTCOME = {"rejete": "rejeté", "corrige": "corrigé", "info": "info"}


def _md_cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def to_markdown(r: InvestigationReport) -> str:
    p = r.provenance
    risk, g = r.risk, r.graph
    out: list[str] = [
        f"# Note d'enquête LCB-FT — transaction {r.tx_id}",
        "",
        f"> {r.disclaimer}",
        "",
        "| | |",
        "|---|---|",
        f"| Identifiant d'analyse | `{p.run_id}` |",
        f"| Date (UTC) | {p.generated_at} |",
        f"| Statut | **{_STATUS[r.status]}** |",
        f"| Suggestion de priorisation | **{r.recommendation.intitule}** (règle {r.recommendation.rule}) |",
        f"| Niveau de confiance du rapport | **{_CONF[r.confidence.level]}** |",
        "",
    ]
    if r.drift_warning:
        out += [f"> ⚠️ **{r.drift_warning}**", ""]

    out += ["## 1. Synthèse", "", r.summary, ""]
    if r.prosecution_synthesis:
        out += [f"*Synthèse de l'agent à charge :* {r.prosecution_synthesis}", ""]
    if r.red_team_synthesis:
        out += [f"*Synthèse de la Red Team :* {r.red_team_synthesis}", ""]

    out += [
        "## 2. Score de risque et explication",
        "",
        f"- Score du modèle LightGBM : **{risk.score:.4f}**, supérieur à **{risk.score_percentile_train:.1f} %** "
        "des transactions de la période d'entraînement.",
        f"- Pas de temps {risk.time_step} (période {_PERIOD[risk.period]} du modèle) ; période de dérive : "
        f"{'oui' if risk.after_drift else 'non'}.",
        f"- Part de l'explication SHAP : {risk.local_share:.0%} caractéristiques propres à la transaction, "
        f"{risk.neighbourhood_share:.0%} voisinage.",
        "",
        "| Caractéristique (anonyme) | Groupe | Valeur standardisée | Percentile (entraînement) | Contribution SHAP |",
        "|---|---|---|---|---|",
    ]
    for c in risk.top_contributions:
        grp = "transaction" if c.group == "local" else "voisinage"
        out.append(f"| {c.feature} | {grp} | {c.value_z:+.2f} | {c.percentile_train:.0f} | {c.shap:+.3f} |")
    out += [
        "",
        "Une contribution positive rapproche la transaction de la classe « illicite » (unités : log-odds).",
        "",
        "## 3. Comportement observé (calculé par le code)",
        "",
        f"Sources : {g.in_degree} · destinations : {g.out_degree} · contreparties : {g.n_counterparties} · "
        f"contreparties à score élevé : {g.n_high_risk_counterparties} · "
        f"longueur de chaîne de transit : {g.chain_length}",
        "",
    ]
    out += [f"- {b.statement_fr}" for b in r.behaviour] + [""]

    out += ["## 4. Arguments à charge", ""]
    if not r.charges:
        out += [
            "Aucun argument à charge vérifié."
            if r.status == "complet"
            else "Enquête refusée : aucun argument n'a pu être étayé.",
            "",
        ]
    for i, a in enumerate(r.charges, start=1):
        out += [f"**C{i}.** {a.statement}", ""]
        out += ["- Faits : " + " ; ".join(f"`{f.key}` = {f.value}" for f in a.evidence)]
        for c in a.citations:
            out.append(
                f"- Source : {c.publisher}, *{c.document}*, {c.reference} — « {_short(c.extract)} » [`{c.chunk_id}`]"
            )
        out.append("")

    out += ["## 5. Arguments à décharge (Red Team)", ""]
    if not r.discharges:
        out += ["Aucun argument à décharge retenu." if r.status == "complet" else "Non examiné (enquête refusée).", ""]
    for i, a in enumerate(r.discharges, start=1):
        out += [f"**D{i}.** {a.statement} — *force : {_STRENGTH[a.strength]}*", ""]
        out += ["- Preuves : " + " ; ".join(f"`{f.key}` = {f.value}" for f in a.evidence)]
        for c in a.citations:
            out.append(
                f"- Source : {c.publisher}, *{c.document}*, {c.reference} — « {_short(c.extract)} » [`{c.chunk_id}`]"
            )
        out.append("")

    out += [
        "## 6. Suggestion de priorisation et confiance",
        "",
        f"**{r.recommendation.intitule}** — règle {r.recommendation.rule}. {r.recommendation.rationale}",
        "",
        f"Niveau de confiance du rapport : **{_CONF[r.confidence.level]}**",
        "",
    ]
    out += [f"- {x}" for x in r.confidence.reasons] + [""]
    out += ["La suggestion est calculée par des règles fixes (config.yaml), jamais par le modèle de langage.", ""]

    out += ["## 7. Base réglementaire", ""]
    if not r.regulatory_basis:
        out += ["Aucune source citée.", ""]
    else:
        out += ["| Source | Texte | Référence | Cité pour | Lien |", "|---|---|---|---|---|"]
        for ref in r.regulatory_basis:
            side = " et ".join("charge" if s == "charge" else "décharge" for s in ref.cited_by)
            recs = f" (mentionne {', '.join(ref.fatf_recommendations)})" if ref.fatf_recommendations else ""
            link = f"[lien]({ref.url})" if ref.url else ""
            out.append(
                f"| {ref.publisher} | {_md_cell(ref.document)} | "
                f"{_md_cell(ref.reference)} — {_md_cell(ref.section)}{recs} "
                f"| {side} | {link} |"
            )
        out.append("")

    out += ["## 8. Limites et avertissements", ""] + [f"- {x}" for x in r.limitations] + [""]

    out += ["## 9. Contrôles automatiques", ""]
    if not r.guardrails:
        out += [
            "Aucun événement : toutes les citations, tous les chiffres et toutes les références ont été vérifiés.",
            "",
        ]
    else:
        out += ["| Agent | Contrôle | Résultat | Détail |", "|---|---|---|---|"]
        out += [f"| {e.agent} | {e.check} | {_OUTCOME[e.outcome]} | {_md_cell(e.detail)} |" for e in r.guardrails] + [
            ""
        ]

    out += [
        "## 10. Traçabilité",
        "",
        f"- Journal d'audit : `{p.audit_log}` (identifiant `{p.run_id}`, chaîne de hachage SHA-256)",
        f"- Modèle de langage : {p.llm_model or 'n/a'} · "
        f"modèle de risque (SHA-256) : `{(p.lgbm_model_sha256 or 'n/a')[:16]}…`",
        f"- Index : {p.index_chunks} passages, embeddings `{p.embedding_model}`, recherche `{p.retrieval_mode}` · "
        f"commit `{p.git_commit}`",
        "",
    ]
    return "\n".join(out)


# ---------------------------------------------------------------------- PDF
_PDF_SAFE = str.maketrans(
    {"\u202f": " ", "\u00a0": " ", "≥": ">=", "≤": "<=", "≈": "~", "→": "->", "⚠": "!", "️": "", "‑": "-", "−": "-"}
)


def _x(text: object) -> str:
    """Escape for reportlab paragraphs and keep to characters the base-14 fonts can draw (cp1252)."""
    s = str(text).translate(_PDF_SAFE)
    s = s.encode("cp1252", errors="replace").decode("cp1252")
    return html.escape(s, quote=False)


def to_pdf(r: InvestigationReport, path: Path) -> Path:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_JUSTIFY
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    ss = getSampleStyleSheet()
    navy = colors.HexColor("#1f3a5f")
    h1 = ParagraphStyle("h1", parent=ss["Title"], fontSize=16, textColor=navy, spaceAfter=6)
    h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12, textColor=navy, spaceBefore=10, spaceAfter=4)
    body = ParagraphStyle("b", parent=ss["BodyText"], fontSize=9.2, leading=12.5, alignment=TA_JUSTIFY, spaceAfter=4)
    small = ParagraphStyle("s", parent=body, fontSize=8, leading=10, textColor=colors.HexColor("#444444"))
    cell = ParagraphStyle("c", parent=body, fontSize=7.8, leading=9.6, alignment=0, spaceAfter=0)
    warn = ParagraphStyle(
        "w", parent=body, backColor=colors.HexColor("#fdecea"), borderPadding=5, spaceBefore=4, spaceAfter=8
    )
    note = ParagraphStyle("n", parent=small, backColor=colors.HexColor("#f2f4f7"), borderPadding=5, spaceAfter=8)

    story: list = []

    def para(text: str, style=body) -> None:
        story.append(Paragraph(text, style))

    def table(rows: list[list[str]], widths: list[float]) -> None:
        data = [[Paragraph(_x(c) if not str(c).startswith("<") else c, cell) for c in row] for row in rows]
        t = Table(data, colWidths=[w * cm for w in widths], hAlign="LEFT", repeatRows=1)
        t.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dfe7f2")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 2),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ]
            )
        )
        story.extend([t, Spacer(1, 6)])

    p = r.provenance
    risk, g = r.risk, r.graph
    para(_x(f"Note d'enquête LCB-FT — transaction {r.tx_id}"), h1)
    para(_x(r.disclaimer), note)
    table(
        [
            ["Rubrique", "Valeur"],
            ["Identifiant d'analyse", p.run_id],
            ["Date (UTC)", p.generated_at],
            ["Statut", _STATUS[r.status]],
            ["Suggestion de priorisation", f"{r.recommendation.intitule} (règle {r.recommendation.rule})"],
            ["Niveau de confiance du rapport", _CONF[r.confidence.level]],
        ],
        [5.5, 11.5],
    )
    if r.drift_warning:
        para("<b>" + _x(r.drift_warning) + "</b>", warn)

    para("1. Synthèse", h2)
    para(_x(r.summary))
    if r.prosecution_synthesis:
        para("<i>Synthèse de l'agent à charge :</i> " + _x(r.prosecution_synthesis))
    if r.red_team_synthesis:
        para("<i>Synthèse de la Red Team :</i> " + _x(r.red_team_synthesis))

    para("2. Score de risque et explication", h2)
    para(
        _x(
            f"Score LightGBM {risk.score:.4f}, supérieur à {risk.score_percentile_train:.1f} % des transactions de la "
            f"période d'entraînement. Pas de temps {risk.time_step} (période {_PERIOD[risk.period]}). "
            "Explication SHAP : "
            f"{risk.local_share:.0%} transaction, {risk.neighbourhood_share:.0%} voisinage."
        )
    )
    table(
        [["Caractéristique", "Groupe", "Valeur std.", "Percentile", "SHAP"]]
        + [
            [
                c.feature,
                "transaction" if c.group == "local" else "voisinage",
                f"{c.value_z:+.2f}",
                f"{c.percentile_train:.0f}",
                f"{c.shap:+.3f}",
            ]
            for c in risk.top_contributions
        ],
        [3.2, 3.2, 3.2, 3.2, 3.2],
    )

    para("3. Comportement observé (calculé par le code)", h2)
    para(
        _x(
            f"Sources {g.in_degree} · destinations {g.out_degree} · contreparties {g.n_counterparties} · "
            f"à score élevé {g.n_high_risk_counterparties} · chaîne de transit {g.chain_length}"
        ),
        small,
    )
    for b in r.behaviour:
        story.append(Paragraph(_x(b.statement_fr), body, bulletText="•"))

    para("4. Arguments à charge", h2)
    if not r.charges:
        para(
            _x(
                "Aucun argument à charge vérifié."
                if r.status == "complet"
                else "Enquête refusée : aucun argument n'a pu être étayé."
            )
        )
    for i, a in enumerate(r.charges, start=1):
        para(f"<b>C{i}.</b> " + _x(a.statement))
        para(_x("Faits : " + " ; ".join(f"{f.key} = {f.value}" for f in a.evidence)), small)
        for c in a.citations:
            para(
                _x(f"Source : {c.publisher}, {c.document}, {c.reference} — « {_short(c.extract)} » [{c.chunk_id}]"),
                small,
            )

    para("5. Arguments à décharge (Red Team)", h2)
    if not r.discharges:
        para(_x("Aucun argument à décharge retenu." if r.status == "complet" else "Non examiné (enquête refusée)."))
    for i, a in enumerate(r.discharges, start=1):
        para(f"<b>D{i}.</b> " + _x(a.statement) + f" <i>(force : {_x(_STRENGTH[a.strength])})</i>")
        para(_x("Preuves : " + " ; ".join(f"{f.key} = {f.value}" for f in a.evidence)), small)
        for c in a.citations:
            para(
                _x(f"Source : {c.publisher}, {c.document}, {c.reference} — « {_short(c.extract)} » [{c.chunk_id}]"),
                small,
            )

    para("6. Suggestion de priorisation et confiance", h2)
    para(
        f"<b>{_x(r.recommendation.intitule)}</b> — règle {_x(r.recommendation.rule)}. " + _x(r.recommendation.rationale)
    )
    para(f"Niveau de confiance du rapport : <b>{_x(_CONF[r.confidence.level])}</b>")
    for reason in r.confidence.reasons:
        story.append(Paragraph(_x(reason), body, bulletText="•"))
    para(_x("La suggestion est calculée par des règles fixes (config.yaml), jamais par le modèle de langage."), small)

    para("7. Base réglementaire", h2)
    if r.regulatory_basis:
        rows = [["Source", "Texte", "Référence", "Cité pour", "Lien"]]
        for ref in r.regulatory_basis:
            side = " et ".join("charge" if s == "charge" else "décharge" for s in ref.cited_by)
            recs = f" (mentionne {', '.join(ref.fatf_recommendations)})" if ref.fatf_recommendations else ""
            link = f'<link href="{html.escape(ref.url)}" color="blue">ouvrir</link>' if ref.url else ""
            rows.append([ref.publisher, ref.document, f"{ref.reference} — {ref.section}{recs}", side, link])
        table(rows, [1.9, 5.0, 5.6, 2.0, 1.5])
    else:
        para("Aucune source citée.")

    para("8. Limites et avertissements", h2)
    for x in r.limitations:
        story.append(Paragraph(_x(x), body, bulletText="•"))

    para("9. Contrôles automatiques", h2)
    if r.guardrails:
        table(
            [["Agent", "Contrôle", "Résultat", "Détail"]]
            + [[e.agent, e.check, _OUTCOME[e.outcome], e.detail] for e in r.guardrails],
            [2.0, 2.8, 1.8, 10.4],
        )
    else:
        para("Aucun événement : toutes les citations, chiffres et références ont été vérifiés.")

    para("10. Traçabilité", h2)
    para(
        _x(
            f"Journal d'audit {p.audit_log} (identifiant {p.run_id}, chaîne SHA-256). Modèle de langage {p.llm_model}. "
            f"Modèle de risque SHA-256 {(p.lgbm_model_sha256 or 'n/a')[:16]}… Index {p.index_chunks} passages "
            f"({p.embedding_model}, recherche {p.retrieval_mode}). Commit {p.git_commit}."
        ),
        small,
    )

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    SimpleDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm,
        title=f"Note d'enquête LCB-FT {r.tx_id}",
        author="AML Investigation Copilot",
    ).build(story)
    return path


def export(r: InvestigationReport, out_dir: Path, formats: tuple[str, ...] = ("md", "pdf", "json")) -> list[Path]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = f"enquete_{r.tx_id}_{r.provenance.run_id[:8]}"
    written = []
    if "md" in formats:
        p = out_dir / f"{stem}.md"
        p.write_text(to_markdown(r), encoding="utf-8")
        written.append(p)
    if "json" in formats:
        p = out_dir / f"{stem}.json"
        p.write_text(r.model_dump_json(indent=2), encoding="utf-8")
        written.append(p)
    if "pdf" in formats:
        written.append(to_pdf(r, out_dir / f"{stem}.pdf"))
    return written
