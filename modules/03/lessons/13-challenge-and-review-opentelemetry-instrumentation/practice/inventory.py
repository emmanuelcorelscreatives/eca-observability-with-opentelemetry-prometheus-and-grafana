import os
import sys
from werkzeug.serving import make_server
from flask import Flask, jsonify
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from trace_setup import set_up_tracing

tracer = set_up_tracing("inventory-api")
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)


@app.post("/reserve")
def reserve():
    with tracer.start_as_current_span("inventory.check_stock"):
        return jsonify({"reserved": True})


if __name__ == "__main__":
    with make_server("127.0.0.1", int(os.getenv("LAB_INVENTORY_PORT", "8001")), app) as server:
        print(f"Ready on {server.server_port}", file=sys.stderr, flush=True)
        server.serve_forever()
