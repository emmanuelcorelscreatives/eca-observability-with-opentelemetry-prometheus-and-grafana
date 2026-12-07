Observability with OpenTelemetry, Prometheus and Grafana — Lesson 7: Challenge and review: Service map and telemetry plan
Resource: challenge-case.md
Purpose: Provides the worked example’s explicit request records and application-path input.

# Worked example: order requests

These records are exercise inputs, not output from an application run during this lesson.

## Baseline
- Endpoint: POST /orders
- Order choice: delivery
- Test environment: unchanged between cases
- Expected: HTTP 201
- Observed: HTTP 201, 240 ms

## Changed case
- Endpoint: POST /orders
- Order choice: pickup
- Slot available in test setup
- Test environment: unchanged between cases
- Only changed input: order choice
- Expected: HTTP 201
- Observed: HTTP 503, 8.2 s

## Request-path note
- delivery: checkout-api -> inventory-service -> payment-service
- pickup: checkout-api -> pickup-slot-service -> inventory-service -> payment-service
- The pickup-slot-service call is conditional on pickup. The path note describes the intended application path; it does not identify the cause of the recorded 503.

Verified course plan date: 2026-11-04