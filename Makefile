# Each target is a thin alias: on Windows without make, run the command on the right directly.
PY ?= python

.PHONY: install docs index test lint review-export review-apply eval-retrieval eval-retrieval-draft prepare-elliptic eval-risk

install:
	$(PY) -m pip install torch --index-url https://download.pytorch.org/whl/cpu
	$(PY) -m pip install -e ".[dev]"

docs:
	$(PY) -m scripts.download_docs

index:
	$(PY) -m scripts.build_index

test:
	$(PY) -m pytest -q

lint:
	$(PY) -m ruff check src scripts eval tests

review-export:
	$(PY) -m eval.review export

review-apply:
	$(PY) -m eval.review apply

eval-retrieval:
	$(PY) -m eval.retrieval_eval

eval-retrieval-draft:
	$(PY) -m eval.retrieval_eval --draft

prepare-elliptic:
	$(PY) -m scripts.prepare_elliptic

eval-risk:
	$(PY) -m eval.risk_eval
