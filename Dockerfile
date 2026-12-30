FROM python:3.13.0-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1

RUN useradd --create-home --uid 10001 appuser

COPY projects/src/ ./projects/src/
COPY modules/ ./modules/

USER appuser

CMD ["python", "-m", "projects.src.missing_app"]
