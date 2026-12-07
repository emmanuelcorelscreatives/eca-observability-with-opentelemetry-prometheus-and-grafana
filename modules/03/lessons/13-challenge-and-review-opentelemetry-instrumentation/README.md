# 13. Challenge and review: OpenTelemetry instrumentation

[Course index](../../../../README.md)

## Learning objective

Find and correct a broken request-path trace under a changed boundary condition.

## Materials

- [Two-service worker-boundary challenge fixture](resources/01-Two-service-worker-boundary-challenge-fixture.txt) — Provide complete application code for the demonstrated changed request, plus the exact one-line-boundary repair. Use the already prepared Python environment from the previous build with Flask, requests, the OpenTelemetry Python API and SDK, and the Flask and requests instrumentation packages.
- [Challenge commands and evidence record](resources/02-Challenge-commands-and-evidence-record.txt) — Run both request conditions and preserve a concrete before-and-after trace comparison.

- [Pinned dependencies, runnable cases and verified trace outcomes](practice/README.md) — Use the separate challenge environment rather than the previous SDK-only setup.

## Check your understanding

You can recognize and repair an incomplete or confusing request trace.

## Next lesson

Next, route the telemetry through a Collector pipeline.
