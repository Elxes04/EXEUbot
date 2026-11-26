# Use a lightweight base Python image
FROM python:3.12-slim

# Prevent Python from writing .pyc files and buffer output
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set the working directory
WORKDIR /app

# Install system dependencies (FFmpeg for media downloads) and purge apt cache
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN pip install --no-cache-dir poetry

# Copy dependency definitions
COPY pyproject.toml poetry.lock ./

# Install runtime dependencies directly in system environment
RUN poetry config virtualenvs.create false && \
    poetry install --without dev --no-interaction --no-ansi

# Copy project files
COPY . .

# Run as a non-privileged user for container security
RUN useradd -m -u 1000 userbot && \
    chown -R userbot:userbot /app
USER userbot

# Specify the container startup command
CMD ["python", "main.py"]
