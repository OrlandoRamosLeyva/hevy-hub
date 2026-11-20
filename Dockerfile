# ═══════════════════════════════════════════════════════════
# Stage 1: builder — compile heavy dependencies (asyncpg)
# ═══════════════════════════════════════════════════════════
FROM python:3.13-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev python3-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /install
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt


# ═══════════════════════════════════════════════════════════
# Stage 2: base — common to dev and prod
# ═══════════════════════════════════════════════════════════
FROM python:3.13-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/workspace

# Only libpq runtime (not -dev)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 curl git \
    && rm -rf /var/lib/apt/lists/*

# Copy compiled dependencies from builder
COPY --from=builder /install /usr/local

WORKDIR /workspace
EXPOSE 8000


# ═══════════════════════════════════════════════════════════
# Stage 3: dev — hot reload, code via bind mount
# ═══════════════════════════════════════════════════════════
FROM base AS dev

COPY requirements.txt .
COPY requirements-dev.txt .
RUN pip install --no-cache-dir -r requirements-dev.txt

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


# ═══════════════════════════════════════════════════════════
# Stage 4: prod — no dev tools, non-root
# ═══════════════════════════════════════════════════════════
FROM base AS prod

COPY . .

RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /workspace
USER appuser

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", \
    "app.main:app", "--bind", "0.0.0.0:8000", \
    "--workers", "4", "--access-logfile", "-", "--error-logfile", "-"]