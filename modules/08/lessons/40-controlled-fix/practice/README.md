# Controlled-fix comparison: validate before interpreting

Use the source-only `controlled_fix.py`, not the original download wrapper. Python3.10+ standard library only. Its `serve`, `measure` and `compare` modes have different effects: **compare** reads CSV files; **serve** starts a local HTTP server; **measure** sends requests and overwrites the named file. Do not start a server or overwrite evidence simply to check a saved comparison.

```sh
python3 controlled_fix.py compare before.csv after.csv
```

This lesson expects40measured requests per run, with columns `duration_ms,status,match`. Do not substitute lesson42's50-row timestamp/hash schema or the later simulated review's75rows per group. Invalid durations, nonmatching responses or incomplete rows now block comparison. A zero baseline yields an undefined percent change. Median uses the average of the two central sorted values for40samples; nearest-rank p95 is the38th sorted observation.

The reported percentage is **(after−before)/before**, so a negative value means lower latency. Lesson42's comparator instead labels **(before−after)/before** as an improvement: a positive value means lower latency. The signs differ because the labels and formulas differ; do not copy one into the other's report without translation.

The checker was tested with temporary synthetic CSVs, not an actual serial/parallel performance run. No measured before/after results are supplied. For a real isolated lab, retain command, code version/mode, run window, workload, response validation, environment and raw output. Matching40responses does not establish stable conditions, concurrency safety, error behavior, causal benefit, or production performance. Serial versus parallel calls are appropriate only if dependencies are independent; the example does not prove that condition in another system. Negative percent is not permission to deploy.

Server mode binds loopback port8765, shared with the separate lesson42 example. Never run both there at once or replace an unrelated listener. Use a disposable authorized lab; stop only your own process. Install no production services and make no host topology changes for this material exercise.
