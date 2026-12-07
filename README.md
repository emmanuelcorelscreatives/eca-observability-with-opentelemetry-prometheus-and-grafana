# Observability with OpenTelemetry, Prometheus and Grafana

Emmanuel Corels Academy

Turn a distributed application into a system you can investigate with confidence. You’ll develop one project through eight practical stages: plan the service map, instrument requests, route telemetry, query metrics, correlate logs, build dashboards and alerts, and test a performance fix. The final project brings those pieces together in an instrumented multi-service app with a documented slow-request investigation and a concise handover pack. Guided builds and deliberately changed or failing cases help you distinguish application behavior from gaps in the evidence. The course uses a documented, tested tool combination; where an exercise requires a feature unavailable in a learner’s environment, a clearly labeled simulation can support the concept without being presented as live deployment evidence. Independent practice and project work are additional to the 14 hours of video.

## Using these materials

Work through the modules in order. Each lesson page identifies its objective and supplied resources. Read setup instructions in each resource before running commands; examples can be lesson-specific rather than parts of one runnable application. Use an isolated practice environment and synthetic data, not production credentials or systems. Cloud and hosted-service exercises may incur charges; review prerequisites and cleanup instructions first.

Expected results in exercises are expectations, not a claim that a test was executed on your machine. Retain your observations and compare them with the stated checks.
Read the [lab route and capstone boundaries](LAB-ROUTE.md) before combining the practice environments.

## Curriculum

### 1. Opening orientation

- [1. Course Introduction and Landing-Page Video](modules/01/lessons/01-course-introduction-and-landing-page-video/README.md)

### 2. Stage 1: Service map and telemetry plan

- [2. User journeys](modules/02/lessons/02-user-journeys/README.md)
- [3. Signal roles](modules/02/lessons/03-signal-roles/README.md)
- [4. Instrumentation boundaries](modules/02/lessons/04-instrumentation-boundaries/README.md)
- [5. Local stack](modules/02/lessons/05-local-stack/README.md)
- [6. Guided build: Service map and telemetry plan](modules/02/lessons/06-guided-build-service-map-and-telemetry-plan/README.md)
- [7. Challenge and review: Service map and telemetry plan](modules/02/lessons/07-challenge-and-review-service-map-and-telemetry-plan/README.md)

### 3. Stage 2: OpenTelemetry instrumentation

- [8. SDK setup](modules/03/lessons/08-sdk-setup/README.md)
- [9. Spans](modules/03/lessons/09-spans/README.md)
- [10. Context propagation](modules/03/lessons/10-context-propagation/README.md)
- [11. Attributes](modules/03/lessons/11-attributes/README.md)
- [12. Guided build: OpenTelemetry instrumentation](modules/03/lessons/12-guided-build-opentelemetry-instrumentation/README.md)
- [13. Challenge and review: OpenTelemetry instrumentation](modules/03/lessons/13-challenge-and-review-opentelemetry-instrumentation/README.md)

### 4. Stage 3: Collector and telemetry pipelines

- [14. Receivers and exporters](modules/04/lessons/14-receivers-and-exporters/README.md)
- [15. Processors](modules/04/lessons/15-processors/README.md)
- [16. Resource limits](modules/04/lessons/16-resource-limits/README.md)
- [17. Failure behavior](modules/04/lessons/17-failure-behavior/README.md)
- [18. Guided build: Collector and telemetry pipelines](modules/04/lessons/18-guided-build-collector-and-telemetry-pipelines/README.md)
- [19. Challenge and review: Collector and telemetry pipelines](modules/04/lessons/19-challenge-and-review-collector-and-telemetry-pipelines/README.md)

### 5. Stage 4: Prometheus metrics and queries

- [20. Metric types](modules/05/lessons/20-metric-types/README.md)
- [21. Labels](modules/05/lessons/21-labels/README.md)
- [22. PromQL](modules/05/lessons/22-promql/README.md)
- [23. Scrape health](modules/05/lessons/23-scrape-health/README.md)
- [24. Guided build: Prometheus metrics and queries](modules/05/lessons/24-guided-build-prometheus-metrics-and-queries/README.md)
- [25. Challenge and review: Prometheus metrics and queries](modules/05/lessons/25-challenge-and-review-prometheus-metrics-and-queries/README.md)

### 6. Stage 5: Logs and cross-signal diagnosis

- [26. Structured logs](modules/06/lessons/26-structured-logs/README.md)
- [27. Correlation](modules/06/lessons/27-correlation/README.md)
- [28. Redaction](modules/06/lessons/28-redaction/README.md)
- [29. Sampling](modules/06/lessons/29-sampling/README.md)
- [30. Guided build: Logs and cross-signal diagnosis](modules/06/lessons/30-guided-build-logs-and-cross-signal-diagnosis/README.md)
- [31. Challenge and review: Logs and cross-signal diagnosis](modules/06/lessons/31-challenge-and-review-logs-and-cross-signal-diagnosis/README.md)

### 7. Stage 6: Grafana dashboards and alerts

- [32. Dashboard purpose](modules/07/lessons/32-dashboard-purpose/README.md)
- [33. Variables and panels](modules/07/lessons/33-variables-and-panels/README.md)
- [34. Alerts](modules/07/lessons/34-alerts/README.md)
- [35. Runbook links](modules/07/lessons/35-runbook-links/README.md)
- [36. Guided build: Grafana dashboards and alerts](modules/07/lessons/36-guided-build-grafana-dashboards-and-alerts/README.md)
- [37. Challenge and review: Grafana dashboards and alerts](modules/07/lessons/37-challenge-and-review-grafana-dashboards-and-alerts/README.md)

### 8. Stage 7: Performance investigation

- [38. Baseline workload](modules/08/lessons/38-baseline-workload/README.md)
- [39. Latency breakdown](modules/08/lessons/39-latency-breakdown/README.md)
- [40. Controlled fix](modules/08/lessons/40-controlled-fix/README.md)
- [41. Telemetry cost](modules/08/lessons/41-telemetry-cost/README.md)
- [42. Guided build: Performance investigation](modules/08/lessons/42-guided-build-performance-investigation/README.md)
- [43. Challenge and review: Performance investigation](modules/08/lessons/43-challenge-and-review-performance-investigation/README.md)

### 9. Stage 8: Capstone operational package

- [44. Failure exercise](modules/09/lessons/44-failure-exercise/README.md)
- [45. Coverage review](modules/09/lessons/45-coverage-review/README.md)
- [46. Handover](modules/09/lessons/46-handover/README.md)
- [47. Maintenance](modules/09/lessons/47-maintenance/README.md)
- [48. Guided build: Capstone operational package](modules/09/lessons/48-guided-build-capstone-operational-package/README.md)
- [49. Challenge and review: Capstone operational package](modules/09/lessons/49-challenge-and-review-capstone-operational-package/README.md)
