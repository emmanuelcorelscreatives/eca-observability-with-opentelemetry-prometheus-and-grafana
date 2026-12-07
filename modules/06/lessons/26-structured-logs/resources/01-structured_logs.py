Observability with OpenTelemetry, Prometheus and Grafana — Lesson 26: Structured logs
Resource: structured_logs.py
Purpose: Runnable structured-log example for normal, slow, and unavailable checkout conditions.

import argparse
import json
import logging
import sys
import time
from datetime import datetime, timezone

SERVICE = "checkout-api"
ROUTE = "/checkout"


class JsonFormatter(logging.Formatter):
    def format(self, record):
        timestamp = datetime.fromtimestamp(
            record.created, tz=timezone.utc
        ).isoformat(timespec="milliseconds").replace("+00:00", "Z")
        payload = {
            "timestamp": timestamp,
            "severity": record.levelname,
            "service": SERVICE,
            "event": record.event_name,
            "route": ROUTE,
            "outcome": record.outcome,
            "duration_ms": record.duration_ms,
        }
        return json.dumps(payload, separators=(",", ":"))


LOGGER = logging.getLogger(SERVICE)
LOGGER.setLevel(logging.INFO)
LOGGER.propagate = False
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
LOGGER.addHandler(handler)


def emit(level, event, outcome, duration_ms=None):
    LOGGER.log(
        level,
        event,
        extra={
            "event_name": event,
            "outcome": outcome,
            "duration_ms": duration_ms,
        },
    )


def milliseconds_since(start):
    return round((time.perf_counter() - start) * 1000, 2)


def checkout(mode):
    request_start = time.perf_counter()
    emit(logging.INFO, "checkout.started", "started")

    lookup_start = time.perf_counter()
    if mode == "unavailable":
        emit(
            logging.ERROR,
            "inventory.lookup_failed",
            "failed",
            milliseconds_since(lookup_start),
        )
        emit(
            logging.ERROR,
            "checkout.failed",
            "failed",
            milliseconds_since(request_start),
        )
        return 1

    if mode == "slow":
        time.sleep(0.2)

    lookup_duration = milliseconds_since(lookup_start)
    if mode == "slow":
        emit(logging.WARNING, "inventory.lookup_slow", "slow", lookup_duration)
    else:
        emit(logging.INFO, "inventory.lookup_completed", "ok", lookup_duration)

    emit(
        logging.INFO,
        "checkout.completed",
        "ok",
        milliseconds_since(request_start),
    )
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("normal", "slow", "unavailable"))
    args = parser.parse_args()
    raise SystemExit(checkout(args.mode))


Verified course plan date: 2026-11-04