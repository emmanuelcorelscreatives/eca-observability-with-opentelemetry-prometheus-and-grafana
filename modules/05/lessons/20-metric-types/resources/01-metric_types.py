Observability with OpenTelemetry, Prometheus and Grafana — Lesson 20: Metric types
Resource: metric_types.py
Purpose: Runnable, controlled example showing how a completed-request counter, an in-flight gauge, and a duration histogram change during the same request replay.

from prometheus_client import (
    CollectorRegistry,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)

registry = CollectorRegistry()

REQUESTS = Counter(
    'journey_requests_total',
    'Completed example requests',
    registry=registry,
)
ACTIVE = Gauge(
    'journey_inflight_requests',
    'Example requests currently in progress',
    registry=registry,
)
DURATION = Histogram(
    'journey_request_duration_seconds',
    'Example completed request duration in seconds',
    buckets=(0.1, 0.25, 0.5, 1.0),
    registry=registry,
)


def snapshot(stage):
    print(f'\n{stage}')
    text = generate_latest(registry).decode('utf-8')
    wanted = (
        'journey_requests_total ',
        'journey_inflight_requests ',
        'journey_request_duration_seconds_bucket',
        'journey_request_duration_seconds_count ',
        'journey_request_duration_seconds_sum ',
    )
    for line in text.splitlines():
        if line.startswith(wanted):
            print(line)


snapshot('before')

ACTIVE.inc()
ACTIVE.inc()
snapshot('two in progress')

ACTIVE.dec()
REQUESTS.inc()
DURATION.observe(0.08)
snapshot('one completed, one in progress')

ACTIVE.dec()
REQUESTS.inc()
DURATION.observe(0.18)

ACTIVE.inc()
ACTIVE.dec()
REQUESTS.inc()
DURATION.observe(1.2)
snapshot('all completed')


Verified course plan date: 2026-11-04