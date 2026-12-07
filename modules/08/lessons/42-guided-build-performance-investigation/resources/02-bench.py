Observability with OpenTelemetry, Prometheus and Grafana — Lesson 42: Guided build: Performance investigation
Resource: bench.py
Purpose: Repeat the identical quote request, check every response, and save real client timings.

import csv
import hashlib
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone

URL = "http://127.0.0.1:8765/quote"
WARMUPS = 5
MEASURED = 50


def request():
    started = time.perf_counter_ns()
    with urllib.request.urlopen(URL, timeout=10) as response:
        status = response.status
        body = response.read()
    elapsed_ms = (time.perf_counter_ns() - started) / 1_000_000
    if status != 200 or json.loads(body) != {"total": 30}:
        raise RuntimeError("Unexpected quote response; no measurement file written")
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "body_sha256": hashlib.sha256(body).hexdigest(),
        "elapsed_ms": f"{elapsed_ms:.3f}",
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 bench.py before.csv OR python3 bench.py after.csv")
    for _ in range(WARMUPS):
        request()
    rows = [request() for _ in range(MEASURED)]
    with open(sys.argv[1], "w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} successful measured requests to {sys.argv[1]}")


Verified course plan date: 2026-11-04