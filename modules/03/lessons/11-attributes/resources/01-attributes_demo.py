Observability with OpenTelemetry, Prometheus and Grafana — Lesson 11: Attributes
Resource: attributes_demo.py
Purpose: Runnable Python example for choosing bounded span attributes and checking ordinary and unexpected inputs in console-exported spans.

from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor

provider = TracerProvider(
    resource=Resource.create({"service.name": "inventory-service"})
)
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
tracer = provider.get_tracer("attributes-example")


def reserve_stock(source, result, is_retry):
    safe_source = source if source in ("cache", "database") else "other"
    safe_result = result if result in (
        "available", "out_of_stock", "dependency_error"
    ) else "other"

    with tracer.start_as_current_span("inventory.reserve") as span:
        span.set_attribute("app.inventory.source", safe_source)
        span.set_attribute("app.inventory.result", safe_result)
        span.set_attribute("app.inventory.is_retry", is_retry)


reserve_stock("database", "out_of_stock", False)
reserve_stock("cache", "available", True)
reserve_stock("unexpected-source", "unexpected-result", False)


Verified course plan date: 2026-11-04