# Verify query populations and classic histogram arithmetic

New synthetic fixture for the **six exact original lesson22 expressions**. Use official `promtool` (checked with3.16.0), not a live Prometheus instance. From this directory:

```sh
promtool test rules checkout-metrics.test.yml
```

Expected `SUCCESS`: six expressions at minute5and six at minute12. Inputs are counters sampled every minute; the supplied increments are per minute, whereas `rate` reports per second. The unrelated health route has ten times the checkout traffic and must not enter the checkout results.

## Work the expected outputs

Checkout success+error counters increase540+60=600per minute, or10requests/second. Errors increase60per minute=1/second, so the error fraction is0.1(**10%**). Mean duration is sum-rate2seconds/second divided by count-rate10observations/second = **0.2seconds per observation**. The units matter; a duration-sum counter is not itself a latency.

The classic histogram has per-minute cumulative increments:

| Upper bound, seconds | Cumulative observations |
|---|---:|
| 0.1 | 120 |
| 0.3 | 480 |
| 0.5 | 600 |
| +Inf | 600 |

Fraction at or below0.3seconds is480/600=**0.8**. Estimatedp95is **0.45seconds**: rank0.95×600=570lies between480at0.3and600at0.5, so linear interpolation gives0.3+(570−480)/(600−480)×(0.5−0.3). This is a bucket estimate, not the exact percentile of known raw requests. The fixture's synthetic sum120seconds per minute is consistent with the total but does not reconstruct the raw observations.

At minute12, all request/histogram samples are outside the five-minute windows. Each expression returns **no series**, not a known numerical zero. Check collection health and presence/advancement before reporting a value. Healthy target state alone does not establish that each application metric was emitted.

These rates use lesson22's `job="checkout"` and `status_code`. Lesson24 uses `job="checkout-api"` and `status`; lesson25's route-mix challenge uses `job="api"` and `status`. They are separate metric contracts, not interchangeable copied expressions. Inspect your actual exported labels. This fixture does not install instrumentation, prove scrapes, create dashboards or validate a production workload.
