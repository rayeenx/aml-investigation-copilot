# AML Investigation Copilot

Investigation assistant for an AML analyst: given a transaction id from the
Elliptic Bitcoin dataset, it retrieves the model's risk score and SHAP
explanations, searches FATF typology reports and EU AML law for matching
typologies, and drafts an investigation note that cites its sources passage by
passage. It refuses to conclude when no relevant source is found. It assists
the analyst and never decides for them.

> Work in progress. Evaluation results will only be added here once they have
> been produced by the evaluation scripts.

## Setup (Windows / Python 3.11)

```bash
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -e ".[dev]"
copy .env.example .env      # then fill GROQ_API_KEY, GROQ_MODEL, ELLIPTIC_DIR, LGBM_MODEL_PATH
```

`make` targets exist for Linux/macOS; on Windows run the underlying commands.

## Document base

```bash
python -m scripts.download_docs   # EU texts via the EU Publications Office CELLAR API
python -m scripts.build_index     # parse -> chunk -> embed -> FAISS + BM25
python -m scripts.search "funds split across many new addresses"
python -m scripts.ask "Which red flags relate to mixing services?"
```

Sources are listed in [scripts/sources.yaml](scripts/sources.yaml); the
documents themselves are never committed. fatf-gafi.org blocks scripted
downloads (HTTP 403): `download_docs` prints the URLs to save manually into
`data/raw/`, then validates them and records their sha256 in
`data/raw/manifest.json`.

## Tests

```bash
python -m pytest -q
```
