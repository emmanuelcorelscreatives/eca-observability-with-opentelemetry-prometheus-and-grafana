# 42. Guided build: Performance investigation

[Course index](../../../../README.md)

## Learning objective

Diagnose the seeded slow request and verify an improvement with equivalent workloads.

## Materials

- [perf_app.py](resources/01-perf_app.py) — Runnable seeded quote request with trace spans and one removable redundant lookup.
- [bench.py](resources/02-bench.py) — Repeat the identical quote request, check every response, and save real client timings.
- [compare.py](resources/03-compare.py) — Check comparability and calculate before-and-after client latency from saved observations.
- [slow_request_report.txt](resources/04-slow_request_report.txt) — Concise investigation report to complete with observed measurements and trace evidence.
- [Technical references](resources/05-Technical-references.txt) — Source record for the tracing, timing, and Grafana interface used in the exercise.

- [Run-file validation, setup and interpretation limits](practice/README.md) — Reviewed comparator; no actual performance outcome is supplied.

## Check your understanding

Your slow-request report connects a cause, a fix and a comparable measurement.

## Next lesson

Next, test whether the claimed improvement survives a changed condition.

## Python source files

These copies remove the download wrapper from the supplied Python source. Source syntax is checked; the comparator also has synthetic input-validation tests. App dependencies, live timing and full-lab runtime behavior still require the lesson-specific checks. Read the resource instructions before running anything.

- [perf_app.py](practice/perf_app.py)
- [compare.py](practice/compare.py)
- [bench.py](practice/bench.py)
