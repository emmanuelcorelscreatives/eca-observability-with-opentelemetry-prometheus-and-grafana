# Replay metric types locally

Use Python3.10+ in a disposable virtual environment, not the host or an existing application's package environment. From this folder:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install prometheus-client==0.26.0
.venv/bin/python metric_types.py
```

Windows: create with `py -3 -m venv .venv`, then use `.venv\Scripts\python.exe` for pip and the script. The example prints metrics; it does not start a web endpoint or require a collector/Prometheus server. Run the clean source copy, not the original prose-wrapped handout. Do not commit your environment folder.

## Expected results

| Snapshot | Completed counter | In-flight gauge | Histogram count | Sum seconds |
|---|---:|---:|---:|---:|
| Before | 0 | 0 | 0 | 0 |
| Two in progress | 0 | 2 | 0 | 0 |
| One completed | 1 | 1 | 1 | 0.08 |
| All completed | 3 | 0 | 3 | 1.46 |

The final cumulative buckets `le=0.1,0.25,0.5,1.0,+Inf` are **1,2,2,2,3**. An observation of0.08contributes to every bucket above its value, not just one bin. Never add these bucket values to count completed requests; use `_count` or the`+Inf`bucket. `_sum/_count` gives mean1.46/3≈0.487seconds for this replay, not p95. Bounded cumulative buckets do not reconstruct every raw observation or a precise tail percentile.

The three durations are **supplied synthetic observations** (0.08,0.18,1.2seconds), not measured application timings. Re-running creates a new process/registry, so its counter restarts at0; a production counter may also reset on process restart. A counter's absolute total is not a per-second request rate. A gauge describes the sampled state and does not accumulate completed work.

The supplied client version and all four outputs were executed locally in isolation. That does not verify metric export, scraping, cardinality safety, backend storage or live-service health.
