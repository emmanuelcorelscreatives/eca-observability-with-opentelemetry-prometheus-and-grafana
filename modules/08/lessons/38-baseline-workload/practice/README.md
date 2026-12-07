# Baseline workload: runnable source and failure controls

Use [baseline.js](baseline.js), not the prose-wrapped `.js.txt` handout. Install
k6 for your workstation; this recipe was actually checked with k6 **2.4.0** in an
isolated temporary environment. No application, credentials, or remote staging
endpoint is included. Select two safe GET endpoints from an environment you own
or are explicitly authorized to test. Do not put credentials in their URLs.
The script does not follow redirects and discards response bodies.

From this directory on a Bash workstation:

```sh
bash run-baselines.sh
```

This runs the saved 30second warmup/2minute baseline sequence twice at5starts/s,
with20preallocated/maxVUs. Keep the same cache and environment procedure throughout.
The wrapper uses pipefail and stops if k6 or tee fails; fresh output directories
retain earlier evidence. Do not take a failed run's output as an accepted baseline.
On Windows use k6 with the same URL_A/URL_B/WINDOW environment inputs and preserve
its exit code explicitly; this Bash wrapper is not a PowerShell command.

## Correctness conditions and expected results

Each iteration sends one GET. `iterationInTest % 5` selects four primary inputs
then one alternate; finite windows may end on a partial group, so the final exact
ratio need not be4:1. Record actual completed requests, interruptions and drops;
about600scheduled starts in2minutes is not a promise of600completed requests.
A local2second check produced10or11requests depending on boundary scheduling,
with8or9primary and2alternate; that is not evidence about real staging latency.

The original script only recorded `check(status===200)`: k6 returned exit0 even
when2requests returned500. The corrected companion and staged handout require
checks100%, HTTP failure rate0 and dropped iterations0 using k6 thresholds.
The positive local200fixture exited0; the500fixture exited99. Inspect all metrics
as well as the exit code: interrupted iterations, changed inputs, wrong response
semantics or differing environments can still invalidate a comparison.

These gates do not establish application correctness. A wrong body with HTTP200
can pass; add your application's semantic checks before treating real responses
as valid. The fixture verifies scheduling, status gates and source compatibility,
not trace coverage, request latency, sustained capacity or a performance gain.
No workload was sent to any Studio or production endpoint.

Use the original baseline-notes worksheet to record actual UTC windows, URLs
(without secrets), build/data/cache state, generator, k6 version, counts, checks,
median and p95 overall and per variant. Keep separate evidence for failures.
The fixed arrival-rate scenario measures an offered load, not a latency target;
there is deliberately no invented latency SLO threshold here.
