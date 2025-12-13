FROM python:3.11-slim

WORKDIR /app/

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY pyproject.toml README.md ./
RUN pip install --no-cache-dir -e .

# Copy application code
COPY ./app /app/app
COPY ./alembic.ini /app/

# Make scripts executable
COPY ./scripts/prestart.sh /app/
RUN chmod +x /app/prestart.sh

ENV PYTHONPATH=/app

EXPOSE 8000

CMD ["/app/prestart.sh"]
