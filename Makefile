# Each target is a thin alias: on Windows without make, run the command on the right directly.
PY ?= python

.PHONY: install docs index test lint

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
	$(PY) -m ruff check src scripts tests
