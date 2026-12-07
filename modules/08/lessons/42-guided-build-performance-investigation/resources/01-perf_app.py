Observability with OpenTelemetry, Prometheus and Grafana — Lesson 42: Guided build: Performance investigation
Resource: perf_app.py
Purpose: Runnable seeded quote request with trace spans and one removable redundant lookup.

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource, SERVICE_NAME
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

provider = TracerProvider(resource=Resource.create({SERVICE_NAME: "quote-api"}))
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint="http://localhost:4318/v1/traces")))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("quote-api.perf")


def catalog_price():
    with tracer.start_as_current_span("catalog.lookup"):
        time.sleep(0.12)  # Simulated dependency wait; not a real catalog call.
        return 25


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/quote":
            self.send_error(404)
            return
        with tracer.start_as_current_span("GET /quote"):
            with tracer.start_as_current_span("quote.compute"):
                price = catalog_price()
                catalog_price()  # Seeded redundant lookup: delete this entire line for the after run.
                body = json.dumps({"total": price + 5}, separators=(",", ":")).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    try:
        ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        provider.shutdown()


Verified course plan date: 2026-11-04