import os
import json
import sys
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlencode, urlsplit

from opentelemetry import trace
from opentelemetry.trace import SpanKind
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator


if len(sys.argv) != 2 or sys.argv[1] not in ("availability", "inventory"):
    raise SystemExit("Usage: python two_services.py availability|inventory")

role = sys.argv[1]
service_name = "availability-service" if role == "availability" else "inventory-service"
availability_port = int(os.getenv("LAB_AVAILABILITY_PORT", "8080"))
inventory_port = int(os.getenv("LAB_INVENTORY_PORT", "8081"))
port = availability_port if role == "availability" else inventory_port
provider = TracerProvider(resource=Resource.create({"service.name": service_name}))
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("course.availability") if role == "availability" else trace.get_tracer("course.inventory")
propagator = TraceContextTextMapPropagator()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def reply(self, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        target = urlsplit(self.path)
        sku = parse_qs(target.query).get("sku", [""])[0]
        if role == "availability" and target.path == "/availability":
            with tracer.start_as_current_span("GET /availability", kind=SpanKind.SERVER) as entry:
                entry.set_attribute("http.route", "/availability")
                with tracer.start_as_current_span("availability.check") as work:
                    work.set_attribute("app.item_category", "demo")
                    url = f"http://127.0.0.1:{inventory_port}/stock?" + urlencode({"sku": sku})
                    with tracer.start_as_current_span("GET /stock", kind=SpanKind.CLIENT):
                        headers = {}
                        propagator.inject(headers)
                        request = urllib.request.Request(url, headers=headers)
                        with urllib.request.urlopen(request, timeout=5) as response:
                            result = json.load(response)
                self.reply(result)
        elif role == "inventory" and target.path == "/stock":
            incoming = {key.lower(): value for key, value in self.headers.items()}
            parent = propagator.extract(carrier=incoming)
            with tracer.start_as_current_span("GET /stock", context=parent, kind=SpanKind.SERVER) as entry:
                entry.set_attribute("http.route", "/stock")
                with tracer.start_as_current_span("inventory.lookup") as lookup:
                    available = sku == "demo-item"
                    lookup.set_attribute("app.stock_state", "available" if available else "unavailable")
                self.reply({"available": available})
        else:
            self.send_error(404)


with HTTPServer(("127.0.0.1", port), Handler) as server:
    print(f"Ready on {server.server_port}", file=sys.stderr, flush=True)
    server.serve_forever()
