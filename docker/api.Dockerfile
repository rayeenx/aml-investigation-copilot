# API image: FastAPI + retrieval models + LightGBM (CPU only).
# Data (index, Elliptic cache, audit log, regulatory watch) is mounted at /app/data, never baked in.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app \
    HF_HOME=/app/.cache/hf

# libgomp: OpenMP runtime needed by LightGBM and FAISS
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu

# Dependencies from pyproject.toml (runtime + "api" extra), installed before the code for layer caching
COPY pyproject.toml .
RUN python -c "import tomllib; p = tomllib.load(open('pyproject.toml', 'rb'))['project']; \
print('\n'.join(p['dependencies'] + p['optional-dependencies']['api']))" > /tmp/requirements.txt \
    && pip install -r /tmp/requirements.txt

COPY config.yaml .
COPY src/ src/
COPY scripts/ scripts/
COPY eval/ eval/

RUN useradd --create-home --uid 1000 app && mkdir -p /app/.cache/hf /app/data && chown -R app:app /app
USER app

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
    CMD curl -fs http://localhost:8000/health || exit 1
CMD ["uvicorn", "src.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
