# Choose a lab, then carry one application into the capstone

The course teaches eight stages of one **learner project**. Its supplied worked
examples are several independent labs, not one app that can be assembled by
copying files across lesson folders. Follow the module sequence, select the
practice case that serves that lesson, and apply the technique back to your
own authorized project. Keep a record of which application produced each result.

| Route | Setup and expected evidence | Do not substitute |
|---|---|---|
| [5: local demo stack](modules/02/lessons/05-local-stack/practice/README.md) | Pinned OpenTelemetry Demo release with a disposable VM, explicit Compose environment and resolved published ports. Configuration parsed; container/runtime checks are yours. | The demo frontend proxy and dynamically published Collector ports are not a generic host `localhost:3000` or fixed `4318`. |
| [8: Flask SDK setup](modules/03/lessons/08-sdk-setup/practice/README.md) | Separate Python environment with SDK 1.45.1 and compatible Flask instrumentation 0.66b1. Two in-process example checks. | A local server span is not an observed cross-service trace. |
| [10: Node context](modules/03/lessons/10-context-propagation/practice/README.md), [12: two-service trace](modules/03/lessons/12-guided-build-opentelemetry-instrumentation/practice/README.md), [13: worker trace](modules/03/lessons/13-challenge-and-review-opentelemetry-instrumentation/practice/README.md) | Three independent exercises: Node carrier fields, actual Python loopback service chain (SDK 1.45.2), and separate Flask/Requests worker conditions (SDK 1.45.1). | Do not reuse the SDK-only environment for the worker exercise or start examples on overlapping ports. Do not infer the optional Node full exercise was run from the carrier checks. |
| [15: Collector processors](modules/04/lessons/15-processors/practice/README.md) | Separate supplied OTLP/HTTP sample and core Collector 0.164.0; verify two survivor spans and the existing-attribute case. | Native local validation does not prove the Docker image or the demo's Collector ran. |
| [25: PromQL checks](modules/05/lessons/25-challenge-and-review-prometheus-metrics-and-queries/practice/README.md), [26: logs](modules/06/lessons/26-structured-logs/practice/README.md), [37: dashboard investigation](modules/07/lessons/37-challenge-and-review-grafana-dashboards-and-alerts/practice/README.md) | Separate metric series, generated synthetic logs and a worked query rehearsal. | Different service labels, time windows and evidence types cannot be joined by appearances alone. The rehearsal is not a Grafana UI run. |
| [38: k6 baseline](modules/08/lessons/38-baseline-workload/practice/README.md), [42: quote latency](modules/08/lessons/42-guided-build-performance-investigation/practice/README.md), [43: comparison review](modules/08/lessons/43-challenge-and-review-performance-investigation/practice/README.md) | Authorized local load endpoints, a Python `/quote` exercise with a separate OTLP/HTTP receiver, then a numbers/evidence review. | The 50 quote timings are not k6 rates or production timings. Match body semantics, trace parents, workload and analysis population before explaining any difference. |
| [48–49: capstone](modules/09/lessons/48-guided-build-capstone-operational-package/practice/README.md) | Submission and independent-review templates for **your** tested project revision, start instructions, positive/negative requests, evidence and handover. | Templates and draft checks are not a completed deployment or review. Do not replace your project's HTTP method or invent a Compose baseline to fit a command card. |

Before every run, verify ports, dependencies, approved endpoints and output
location. Use separate fresh output paths, preserve failed observations and stop
only processes you started. Do not commit private telemetry or timestamps from
another person's run. Use a standalone safe lab for workload and fault exercises;
never point them at a third-party, shared or production service without approval.

For the capstone, pin the actual application revision once, apply changes one
at a time, and track the previous and new revisions in the investigation. Write
which checks you ran, which results were observed, and which features remain
simulated or unverified. A passing isolated fixture cannot establish the final
application's expected negative behavior, production causation or readiness.
