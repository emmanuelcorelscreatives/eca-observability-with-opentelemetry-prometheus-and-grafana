Observability with OpenTelemetry, Prometheus and Grafana — Lesson 29: Sampling
Resource: sampling_evidence.py
Purpose: A runnable, controlled request set with repeatable partial trace and log views.

import sys

failures = {4, 7, 13, 17}
requests = [
    (number, "error" if number in failures else "ok")
    for number in range(1, 21)
]
traces = [row for row in requests if row[0] % 5 == 1]
logs = [row for row in requests if row[0] % 6 == 4]


def show(name, rows):
    ids = " ".join(
        f"{number:02d}{'!' if status == 'error' else ''}"
        for number, status in rows
    )
    errors = sum(status == "error" for _, status in rows)
    print(f"{name}: {ids}")
    print(f"count={len(rows)} errors={errors}")


if len(sys.argv) != 2 or sys.argv[1] not in ("complete", "sampled"):
    raise SystemExit("use: python3 sampling_evidence.py complete|sampled")

if sys.argv[1] == "complete":
    show("REQUESTS", requests)
else:
    show("TRACES", traces)
    show("LOGS", logs)
    trace_ids = {number for number, _ in traces}
    log_ids = {number for number, _ in logs}
    shared_ids = sorted(trace_ids & log_ids)
    print("BOTH:", " ".join(f"{number:02d}" for number in shared_ids))


Verified course plan date: 2026-11-04