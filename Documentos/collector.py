import asyncio
import httpx
from collections import deque

METRICS_URL = "http://127.0.0.1:8000/metrics"

# ventana de métricas (últimos 60 segundos)
metrics_window = deque(maxlen=60)


async def fetch_metrics(client):
    response = await client.get(METRICS_URL)
    return response.json()


def evaluate_rules(metrics):

    # regla crítica
    if metrics["fraud_service_latency"] is None:
        print("🚨 CRITICAL: Fraud service down")

    # retry storm
    if metrics["retry_rate"] > 0.15 and metrics["queue_depth"] > 50:
        print("⚠️ IMMEDIATE: Possible retry storm detected")

    # db latency
    if metrics["db_latency"] > 200:
        print("⚠️ IMMEDIATE: Database latency high")

    # preventiva p99
    if metrics["p99_latency_ms"] > 200:
        print("🟡 PREVENTIVE: High p99 latency")


async def collector_loop():

    async with httpx.AsyncClient() as client:

        while True:
            try:
                metrics = await fetch_metrics(client)

                metrics_window.append(metrics)

                print("metrics:", metrics)

                evaluate_rules(metrics)

            except Exception as e:
                print("collector error:", e)

            await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(collector_loop())