# Each target is a thin alias: on Windows without make, run the command on the right directly.
PY ?= python

.PHONY: install docs index test lint review-export review-apply eval-retrieval eval-retrieval-draft prepare-elliptic eval-risk investigate verify-audit regwatch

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

# make investigate TX=70328739
investigate:
	$(PY) -m scripts.investigate $(TX)

verify-audit:
	$(PY) -m scripts.verify_audit

regwatch:
	$(PY) -m scripts.regwatch
