FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# System packages required by the GrokYT pipeline:
# - ffmpeg: MoviePy / ffmpeg-python video + audio editing and muxing
# - git, curl, ca-certificates: source control and outbound API calls (xAI, YouTube, edge-tts)
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ffmpeg \
        git \
        curl \
        ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
