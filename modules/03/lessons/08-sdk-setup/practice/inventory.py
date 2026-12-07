from flask import Flask
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from telemetry import init_telemetry

init_telemetry("inventory-api")
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)


@app.get("/availability")
def availability():
    return "inventory ready\n"
