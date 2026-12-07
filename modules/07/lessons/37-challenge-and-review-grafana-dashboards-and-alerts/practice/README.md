# Latency-gap rehearsal: worked query answers

This fixture reproduces the four exact PromQL expressions from the lesson37
verification record. It contains **synthetic constants, not measured latency**.
With Prometheus `promtool` 3.16.0 installed, from this directory run:

```sh
promtool test rules latency-gap.test.yml
```

Expected: SUCCESS. Seven expressions test the four query results and three
strict `> bool 1` comparisons. No server, datasource, contact point or network
request is involved.

| Trial | Successful query result | Strict above 1 comparison |
|---|---|---|
| A: `vector(1.8)` | one sample `{}` = 1.8 | one sample = 1 |
| B: `vector(1.8) unless vector(0)` | no series | no series, **not 0** |
| C: same empty expression | no series | no series, **not 0** |
| D: `vector(0.4)` | one sample `{}` = 0.4 | one sample = 0 |

`unless` is a set operator. The two vectors have matching empty label sets; the
right-hand **zero-valued sample still exists**, so it removes the left-hand
sample. An empty result is neither a query failure nor a measured zero. The
negative check replacing an empty expectation with a zero-valued sample fails
in actual promtool; this is not merely a documentation assertion.

## What remains a real Grafana exercise

B and C have identical data, but different no-data handling. This file does not
model Grafana state or notifications. Use a separate test folder/rule and sandbox
contact point, last-value condition above1, pending0, and record the actual saved
rule evaluation time. Do not send synthetic values to real paging destinations.
A: choose Normal for no data and inspect the above-threshold evaluation.
B: keep Normal and save the empty query; inspect the actual evaluated state.
C: leave the query empty, choose No Data and inspect the separate
DatasourceNoData alert and its **actual route**, which may differ from the latency
rule route. D: restore a returned 0.4 value and record evaluation/recovery.
Rule edits may reset instances: do not invent an uninterrupted state history.

Partial series disappearance is a different case from this all-empty vector:
inspect MissingSeries events rather than declaring global recovery. A query error
also requires separate error handling. Complete the original record only with
observed Grafana results; passing this fixture establishes neither routing nor
notification delivery. Remove only your own rehearsal rule when finished.
