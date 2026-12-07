# Performance exercise: source and measurement checks

The original `.py` downloads are prose-wrapped handouts. Use the source-only `perf_app.py`, `bench.py` and `compare.py` in this directory, after reading the lesson's dependency/setup instructions. `compare.py` is a reviewed replacement for the original comparison body: it validates measurement schema, finite nonnegative timings, UTC order, matching SHA256 body hashes and sequential run windows. The original handout is preserved in course history.

## Run the complete local exercise

Use Python 3 in a fresh virtual environment; the checked direct dependencies are
in [requirements.txt](requirements.txt). Install there, not into a shared service
or host interpreter:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

On Windows use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.
Before starting the app, bring up **your own authorized local** trace stack and
verify that the Collector accepts OTLP **HTTP** traces at `localhost:4318/v1/traces`.
That endpoint is not the gRPC port or a Grafana UI URL. If your local receiver is
elsewhere, change this one endpoint in your lab copy and use the same endpoint
in both runs. The app listens on `127.0.0.1:8765`; if occupied, do not stop someone
else's process. Either free your own port or change both app and client to the
same available local port before both runs.

1. In terminal A, run `.venv/bin/python perf_app.py`. In terminal B, run
   `.venv/bin/python bench.py before.csv`, choosing a fresh filename if needed.
   The client makes five warm-up requests, then saves 50 timed observations.
2. Look for `GET /quote → quote.compute → catalog.lookup` in your trace backend.
   In the before run, expect **two sibling** `catalog.lookup` spans under
   `quote.compute`. The second result is unused; span names alone do not prove
   this. Record a representative trace ID, UTC window and source revision.
3. Stop just your local app with Ctrl+C. In your lab copy remove **only** the
   marked second `catalog_price()` call; keep the first lookup and response
   calculation. Restart the app, keeping the same trace stack, and run
   `.venv/bin/python bench.py after.csv` under the same conditions.
4. Confirm one lookup in the after trace, HTTP 200 with `{"total":30}` in both
   runs, and run the comparator below. Stop your app after the check; do not shut
   down a shared trace stack. Fill in the lesson report with observed results.

A local verification used the actual app handler, benchmark, and OpenTelemetry
HTTP exporter with a temporary loopback OTLP receiver. Both cases produced 55
traces (warm-ups included), 50 measured HTTP 200 responses, and matching body
hashes. The receiver verified every trace parent chain and saw 220 spans before
(two lookups/trace) and 165 after (one lookup/trace). It did not use or verify
Grafana or the learner's Collector/backend configuration. The 120 ms sleeps are
simulated waits; neither that duration nor the measured change is a production
performance expectation. Do not copy someone else's timestamps or trace IDs into
your report.

## Compare existing lab runs

```sh
python3 compare.py before.csv after.csv
```

Each input must be a50-row CSV from `bench.py`, with headers `timestamp_utc,status,body_sha256,elapsed_ms`. Keep warmups out of the file. The comparator reports nearest-rank p50 and p95, the before/after windows and descriptive relative changes. A zero baseline produces “not defined,” not an infinite or invented percentage. A comparison with slower after-values produces a negative improvement; do not relabel it a success.

No measured before/after CSVs are shipped as actual results. Write files from **your own authorized local lab** and preserve failed run evidence. The comparator tests include synthetic measurements with known percentiles. A separate actual local HTTP/OTLP check exercised the app as described above. Neither is evidence of a production speedup.

## Conditions the comparator cannot prove

Same body hash and50HTTP200statuses do not establish equivalent data, dependencies, concurrent load, caching, machine state, request path or trace coverage. Keep the exact code/configuration versions, request workload, service identities, environment and expected semantic response check with your report. Avoid mixed before/after windows, workload changes, cherry-picked runs and unsupported causal claims. With50samples, nearest-rank p95 is the48th sorted measurement, not evidence of a stable production tail distribution. Wall-clock order can move during clock corrections: investigate a rejected window rather than rewriting timestamps to force a pass.

The original `bench.py` writes a named CSV in overwrite mode. Preserve each actual run under a unique path or copy it before repeating; never overwrite the only record of a failed or surprising observation. Its client timings do not prove server span timing. The comparator itself is offline; it does not start the app, a trace collector, or any other process.
