# Pinned CPU image for the offline demo, generation, verification and scoring. No credentials needed.
FROM python:3.12.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements.txt requirements-dev.txt pyproject.toml ./
RUN pip install -r requirements.txt pytest==8.4.2
COPY ownership_factory ./ownership_factory
COPY web ./web
COPY assets ./assets
COPY tests ./tests
COPY docs ./docs
COPY README.md ./
COPY scripts/verify_all.py scripts/label_free_check.py ./scripts/
RUN pip install --no-deps -e .
# Frozen datasets and recorded evidence are copied if present in the build context (see .dockerignore).
COPY data/dataset ./data/dataset
COPY data/dataset-v2 ./data/dataset-v2
COPY data/dataset-v3 ./data/dataset-v3
COPY data/dataset-v4 ./data/dataset-v4
COPY data/dataset-v5 ./data/dataset-v5
COPY evidence/bundles ./evidence/bundles
COPY evidence/runs ./evidence/runs
COPY evidence/report ./evidence/report
COPY evidence/spend_ledger.jsonl ./evidence/spend_ledger.jsonl
EXPOSE 8765
CMD ["ofactory", "serve", "--host", "0.0.0.0", "--port", "8765"]
