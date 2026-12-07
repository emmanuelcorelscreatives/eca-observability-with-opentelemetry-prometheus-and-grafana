# Ownership, maintenance and authorized access

Instrumentation: [FILL: owner, update path, verification]
Collector: [FILL: owner, config path, verification]
Queries: [FILL: owner, exact source location, metric/label schema]
Dashboards: [FILL: owner, definition path, exact URL/resource]
Alerts: [FILL: owner, definition, no-data/error behavior, tested routes]
Runbook: [FILL: owner, update location, verification]

## Before the live dashboard check

Required view permission and exact Grafana folder/dashboard: [FILL]
Authorized access contact and request process: [FILL]

Sign in with your own authorized account. Open the dashboard and verify the
saved request/service/time range: [FILL: exact live instruction and acceptance condition]

## Restricted-access branch

If access is unavailable, record the attempted step, account role (not secrets),
UTC time and sanitized access error in [REVIEW.md](REVIEW.md). Do not borrow an
administrator session, paste another person's token, or enable anonymous access.

Available packaged definition/sanitized historical evidence: [FILL: actual paths or unavailable]
Those files can support inspection of the delivered package, not prove a required
live check. Mark live verification pending authorized access; do not mark the
application passed or failed based on the permission error alone. After access is
granted, return to the original live instruction and record a new observation.
If access cannot be granted, obtain an authorized alternative meeting the same
acceptance condition before deciding completion. Do not lower that condition to
fit available files.

Application failure versus telemetry absence/error checks: [FILL]
