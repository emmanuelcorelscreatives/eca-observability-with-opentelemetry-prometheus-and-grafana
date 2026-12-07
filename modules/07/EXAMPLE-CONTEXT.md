# Dashboard/alert example boundaries

The saved lessons demonstrate several environments. They are not a single
preprovisioned Grafana installation; preserve each example's identity.

| Lesson | Concrete context | Do not silently substitute |
|---|---|---|
| 33 | single-select `$service` and `$journey`; `http_server_request_duration_seconds_*`, `service_name`, `http_route`, `error_type` | lesson22's `http_requests_total`, `job`, `route`, `status_code` schema |
| 34 | checkout p95, strict above0.8 seconds; 5minute query window, 10minute pending period; Checkout Operations | lesson36's 0.75seconds/1minute policy |
| 35 | Checkout p95 latency high; payments-platform; Service Overview; checkout-api | claim the example dashboard UID exists locally |
| 36 | Frontend p95 request latency high; frontend; strict above0.75seconds; evaluate30seconds, pending1minute | lesson34's checkout threshold/owner |
| 37 | Latency gap rehearsal; constants1.8/0.4 interpreted as seconds; above1, pending0 | measured production latency or notification proof |

Lesson36 uses TestData 0.25/0.90/0.25 to rehearse baseline/breach/recovery, then
requires restoring the original Prometheus source/query. TestData is not an
application measurement. For your real rule, record exact metric names/labels,
request population, histogram units, query lookback, evaluation/pending periods,
no-data/error handling, owner, dashboard/panel and reachable runbook URLs together.
A dashboard variable is not a valid automatic substitution for a fixed alert
query filter. Use the actual installed schema and an explicitly selected scope;
do not average or merge incompatible fixtures. Never relabel missing evidence as
observed results.

[Runnable runbook page and checks](lessons/35-runbook-links/practice/README.md)

[Exact synthetic query rehearsal](lessons/37-challenge-and-review-grafana-dashboards-and-alerts/practice/README.md)
