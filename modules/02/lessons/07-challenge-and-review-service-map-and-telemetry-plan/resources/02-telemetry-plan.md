Observability with OpenTelemetry, Prometheus and Grafana — Lesson 7: Challenge and review: Service map and telemetry plan
Resource: telemetry-plan.md
Purpose: Shows the completed map and evidence-plan revision for the worked example.

# Revised telemetry plan: order request

## Service map
- delivery: checkout-api -> inventory-service -> payment-service
- pickup: checkout-api -> pickup-slot-service -> inventory-service -> payment-service
- pickup-slot-service is called only for pickup.

## Questions and evidence
1. Question: Are pickup orders failing while delivery orders succeed?
   Evidence planned: checkout request outcome and elapsed time by delivery or pickup. These bounded choices describe impact, not the failing dependency.
2. Question: Was pickup-slot-service called, and where did the request wait?
   Evidence planned: checkout request path, outgoing slot call, receiving slot operation, outcome and duration; continue through inventory and payment if reached. A missing slot operation requires checking both routing and trace coverage.
3. Question: Why did checkout return an unsuccessful response?
   Evidence planned: response-decision event with order choice, stage reached, and safe failure category; no customer or order payload. No failure category has been observed for the exercise request.

## Evidence and revision
- Baseline: delivery; expected HTTP 201; observed HTTP 201, 240 ms.
- Changed case: pickup; expected HTTP 201; observed HTTP 503, 8.2 s.
- Only deliberate request change: delivery to pickup.
- Observed: pickup returned HTTP 503 in 8.2 s.
- Confirmed path: pickup calls pickup-slot-service before the shared downstream path.
- Open question: which operation accounted for the wait and response?
- Map revision reason: confirmed conditional pickup-slot-service call was missing.
- Signal revision reason: checkout response does not locate the wait or establish which boundary was reached.
- Limit: the delivery baseline does not exercise pickup; the changed response alone does not confirm a slot-service call or its outcome.

Verified course plan date: 2026-11-04