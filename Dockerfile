# Minimal Dockerfile for running the FastAPI app
FROM python:3.11-slim
WORKDIR /app

# Install deps
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy app and web
COPY . /app

EXPOSE 8080

# Use uvicorn to serve the FastAPI app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
