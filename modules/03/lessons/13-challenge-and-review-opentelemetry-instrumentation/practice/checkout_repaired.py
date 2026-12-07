import contextvars
import os
import sys
from werkzeug.serving import make_server
from threading import Thread

import requests
from flask import Flask, jsonify, request
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from trace_setup import set_up_tracing

tracer = set_up_tracing("checkout-api")
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)
RequestsInstrumentor().instrument()


def reserve_inventory():
    with tracer.start_as_current_span("checkout.reserve_inventory"):
        response = requests.post(
            f"http://127.0.0.1:{int(os.getenv('LAB_INVENTORY_PORT', '8001'))}/reserve",
            json={"sku": "demo"},
            timeout=3,
        )
        response.raise_for_status()


@app.post("/checkout")
def checkout():
    payload = request.get_json(silent=True) or {}
    mode = payload.get("mode", "direct")
    if mode not in ("direct", "thread"):
        return jsonify({"error": "unsupported mode"}), 400

    with tracer.start_as_current_span("checkout.dispatch_inventory"):
        if mode == "thread":
            errors = []

            def run_worker():
                try:
                    reserve_inventory()
                except Exception as exc:
                    errors.append(exc)

            parent_context = contextvars.copy_context()
            worker = Thread(target=lambda: parent_context.run(run_worker))
            worker.start()
            worker.join()
            if errors:
                return jsonify({"accepted": False}), 502
        else:
            reserve_inventory()

    return jsonify({"accepted": True})


if __name__ == "__main__":
    with make_server("127.0.0.1", int(os.getenv("LAB_CHECKOUT_PORT", "8000")), app) as server:
        print(f"Ready on {server.server_port}", file=sys.stderr, flush=True)
        server.serve_forever()
