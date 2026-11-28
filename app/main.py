import os
import time
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="SentinelOps Microservice", version="1.0.0")

REQUEST_COUNT = Counter(
    "sentinelops_requests_total",
    "Total HTTP requests",
    ["endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "sentinelops_request_latency_seconds",
    "Request latency in seconds",
    ["endpoint"],
)
SIMULATE_FAULT = False


@app.get("/health")
def health():
    if SIMULATE_FAULT:
        REQUEST_COUNT.labels(endpoint="/health", status="500").inc()
        return Response(
            content='{"status":"unhealthy"}',
            status_code=500,
            media_type="application/json",
        )
    REQUEST_COUNT.labels(endpoint="/health", status="200").inc()
    return {
        "status": "healthy",
        "environment": os.getenv("APP_ENV", "local"),
        "secret_loaded": bool(os.getenv("DB_PASSWORD")),
    }


@app.get("/work")
def work():
    start = time.time()
    # Light CPU work to demonstrate HPA auto-scaling under load
    total = sum(i * i for i in range(50000))
    REQUEST_LATENCY.labels(endpoint="/work").observe(time.time() - start)
    REQUEST_COUNT.labels(endpoint="/work", status="200").inc()
    return {"result": total}


@app.post("/fault/{state}")
def toggle_fault(state: str):
    global SIMULATE_FAULT
    SIMULATE_FAULT = state.lower() == "on"
    return {"simulate_fault": SIMULATE_FAULT}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
