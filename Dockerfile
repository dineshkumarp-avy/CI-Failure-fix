# TOPIC 8: Docker for FastAPI
# Build:  docker build -t myfastapi .
# Run:    docker run -p 8000:8000 myfastapi

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Start the server (use 0.0.0.0 so it's reachable from outside the container)
CMD ["uvicorn", "08_app:app", "--host", "0.0.0.0", "--port", "8000"]
