FROM python:3.11-slim

# Create a non-root user
RUN useradd -m -u 10001 appuser

WORKDIR /app

# Install dependencies first (better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app.py .

# Switch to non-root user
USER appuser

EXPOSE 8000

# Use gunicorn in containers (production style)
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]

