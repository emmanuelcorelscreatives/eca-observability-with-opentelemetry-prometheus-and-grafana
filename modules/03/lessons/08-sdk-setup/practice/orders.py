from flask import Flask
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from telemetry import init_telemetry

init_telemetry("orders-api")
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)


@app.get("/checkout")
def checkout():
    return "checkout ready\n"
