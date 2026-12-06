# UI image: Streamlit only. It talks to the API over HTTP (API_URL), so no model or data is needed here.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    API_URL=http://api:8000

WORKDIR /app
COPY pyproject.toml .
RUN python -c "import tomllib; p = tomllib.load(open('pyproject.toml', 'rb'))['project']; \
print('\n'.join(p['optional-dependencies']['ui']))" > /tmp/requirements.txt \
    && pip install -r /tmp/requirements.txt

COPY ui/ ui/
RUN useradd --create-home --uid 1000 app
USER app

EXPOSE 8501
CMD ["streamlit", "run", "ui/streamlit_app.py", "--server.address=0.0.0.0", "--server.port=8501", \
     "--server.headless=true", "--browser.gatherUsageStats=false"]
