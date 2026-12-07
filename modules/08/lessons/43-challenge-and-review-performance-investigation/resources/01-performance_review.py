Observability with OpenTelemetry, Prometheus and Grafana — Lesson 43: Challenge and review: Performance investigation
Resource: performance_review.py
Purpose: Runnable local comparison exercise. Python documents the elapsed-time behavior of the performance counter used here. ([docs.python.org](https://docs.python.org/3.12/library/time.html?utm_source=openai))

import csv
import math
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter, sleep

ROUNDS = 3
CALLS_PER_ROUND = 25
WARMUP_CALLS = 5
GROUPS = (
    ("baseline", "expanded"),
    ("candidate", "standard"),
    ("candidate", "expanded"),
)


def selected_request(version, profile):
    # A local simulation, not an application or network request.
    base_wait = 0.018 if version == "baseline" else 0.012
    extra_wait = 0
    if profile == "expanded":
        extra_wait = 0.014 if version == "baseline" else 0.009
    sleep(base_wait + extra_wait)
    return "ok"


def nearest_rank_p95(values):
    ordered = sorted(values)
    return ordered[math.ceil(0.95 * len(ordered)) - 1]


def describe(rows, version, profile):
    group = [
        row for row in rows
        if row["version"] == version and row["profile"] == profile
    ]
    durations = [float(row["duration_ms"]) for row in group]
    failures = sum(row["status"] != "ok" for row in group)
    return {
        "count": len(group),
        "failures": failures,
        "p95": nearest_rank_p95(durations),
    }


def change_percent(before, after):
    return (after - before) / before * 100


def main():
    run_id = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    rows = []
    for repetition in range(1, ROUNDS + 1):
        for version, profile in GROUPS:
            for _ in range(WARMUP_CALLS):
                selected_request(version, profile)
            for sample in range(1, CALLS_PER_ROUND + 1):
                start = perf_counter()
                status = selected_request(version, profile)
                duration_ms = (perf_counter() - start) * 1000
                rows.append({
                    "run_id": run_id,
                    "version": version,
                    "profile": profile,
                    "environment": "local",
                    "workers": 1,
                    "repetition": repetition,
                    "sample": sample,
                    "status": status,
                    "duration_ms": f"{duration_ms:.3f}",
                })

    fields = (
        "run_id", "version", "profile", "environment", "workers",
        "repetition", "sample", "status", "duration_ms",
    )
    with Path("review_results.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    before = describe(rows, "baseline", "expanded")
    mismatched_after = describe(rows, "candidate", "standard")
    matched_after = describe(rows, "candidate", "expanded")

    def group_line(name, result):
        return (
            f"  {name}: calls={result['count']}, "
            f"failures={result['failures']}, "
            f"nearest-rank p95={result['p95']:.3f} ms"
        )

    direction = (
        "lower" if matched_after["p95"] < before["p95"]
        else "not lower"
    )
    lines = [
        f"Run ID: {run_id}",
        "Exercise: local simulated selected request; not application evidence.",
        "Expected: Same input profile, environment, worker count, measured call count, and timing rule.",
        "Observed:",
        group_line("baseline / expanded", before),
        group_line("candidate / standard", mismatched_after),
        group_line("candidate / expanded", matched_after),
        "Draft comparison: baseline / expanded versus candidate / standard; inputs differ.",
        "  p95 change: "
        f"{change_percent(before['p95'], mismatched_after['p95']):+.1f}%",
        "Matched comparison: baseline / expanded versus candidate / expanded.",
        "  p95 change: "
        f"{change_percent(before['p95'], matched_after['p95']):+.1f}%",
        "Revision reason: The draft mixes a version change with an input-profile change.",
        f"Conclusion: Matched candidate p95 is {direction} in this local exercise.",
        "Percent change = (candidate p95 - baseline p95) / baseline p95 * 100.",
        "P95 method: nearest rank over all measured calls in each group.",
    ]
    report = "\n".join(lines) + "\n"
    Path("review_report.txt").write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()

# Save this file as performance_review.py.
# Linux or macOS: python3 performance_review.py
# Windows, when the Python launcher is installed: py -3 performance_review.py


Verified course plan date: 2026-11-04