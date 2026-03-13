from fastapi import FastAPI
import random
from datetime import datetime

app = FastAPI()

# estado global del simulador
current_incident = None


@app.get("/")
def root():
    return {"message": "Payment Metrics Simulator running"}


@app.get("/metrics")
def get_metrics():
    global current_incident

    metrics = {
        "timestamp": datetime.utcnow().isoformat(),
        "transactions_per_second": random.randint(500, 900),
        "p50_latency_ms": random.randint(20, 60),
        "p95_latency_ms": random.randint(80, 140),
        "p99_latency_ms": random.randint(120, 220),
        "error_rate": round(random.uniform(0.0, 0.05), 4),
        "timeout_rate": round(random.uniform(0.0, 0.03), 4),
        "queue_depth": random.randint(0, 20),
        "retry_rate": round(random.uniform(0.0, 0.04), 4),
        "fraud_service_latency": random.randint(50, 100),
        "db_latency": random.randint(20, 60)
    }

    # aplicar incidente activo
    if current_incident == "retry_storm":
        metrics["retry_rate"] = round(random.uniform(0.15, 0.30), 4)
        metrics["queue_depth"] = random.randint(50, 120)
        metrics["transactions_per_second"] = random.randint(1200, 2000)

    elif current_incident == "fraud_down":
        metrics["fraud_service_latency"] = None

    elif current_incident == "db_latency":
        metrics["db_latency"] = random.randint(200, 500)
        metrics["p95_latency_ms"] = random.randint(200, 400)
        metrics["queue_depth"] = random.randint(40, 100)

    return metrics


@app.post("/simulate/retry-storm")
def simulate_retry_storm():
    global current_incident
    current_incident = "retry_storm"
    return {"incident": "retry_storm activated"}


@app.post("/simulate/fraud-down")
def simulate_fraud_down():
    global current_incident
    current_incident = "fraud_down"
    return {"incident": "fraud_down activated"}


@app.post("/simulate/db-latency")
def simulate_db_latency():
    global current_incident
    current_incident = "db_latency"
    return {"incident": "db_latency activated"}


@app.post("/simulate/clear")
def clear_incident():
    global current_incident
    current_incident = None
    return {"incident": "cleared"}
