# Multi-stage build: Builder stage
FROM pytorch/pytorch:2.3.1-cuda12.1-cudnn8-runtime as builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_HTTP_TIMEOUT=120 \
    PATH="/root/.local/bin:$PATH"

# Install build dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential \
    libsndfile1 \
    ffmpeg \
    curl \
    && curl -LsSf https://astral.sh/uv/install.sh | sh \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install Python dependencies with UV
RUN --mount=type=cache,target=/root/.cache/uv \
    uv pip install --system --upgrade pip && \
    uv pip install --system -r requirements.txt

# Download models
COPY download_models.sh .
RUN chmod +x download_models.sh && ./download_models.sh

# Runtime stage - USE SAME BASE IMAGE
FROM pytorch/pytorch:2.3.1-cuda12.1-cudnn8-runtime as runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    PATH="/root/.local/bin:$PATH"

# Minimal runtime dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    libsndfile1 \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy installed packages from builder (correct paths for conda)
COPY --from=builder /opt/conda/lib/python3.10/site-packages /opt/conda/lib/python3.10/site-packages
COPY --from=builder /opt/conda/bin /opt/conda/bin
COPY --from=model-downloader /models /app/models

WORKDIR /app

# Create non-root user and set permissions
RUN useradd -m appuser && \
    mkdir -p ./logs ./secrets && \
    chown -R appuser:appuser /app

# Copy app code (as non-root user)
USER appuser
COPY --chown=appuser:appuser . .

EXPOSE 8000

# Run Uvicorn (without --reload in production)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload", "--workers", "6"]
