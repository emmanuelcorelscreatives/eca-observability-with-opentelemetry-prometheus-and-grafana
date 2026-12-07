import json
import re
import sys
from pathlib import Path


def read_spans(path):
    text = Path(path).read_text(encoding="utf-8")
    decoder = json.JSONDecoder()
    offset = 0
    spans = []
    while offset < len(text):
        while offset < len(text) and text[offset].isspace():
            offset += 1
        if offset < len(text):
            item, offset = decoder.raw_decode(text, offset)
            spans.append(item)
    return spans


def check(condition, message):
    if not condition:
        raise SystemExit("Trace check failed: " + message)


if len(sys.argv) != 3:
    raise SystemExit("Usage: python verify_trace.py availability-spans.txt inventory-spans.txt")

try:
    spans = read_spans(sys.argv[1]) + read_spans(sys.argv[2])
except (OSError, UnicodeError, ValueError) as error:
    raise SystemExit("Trace check failed: cannot read JSON span captures: " + str(error))


def valid_id(value, digits):
    # ConsoleSpanExporter uses a 0x prefix and fixed-width hexadecimal IDs.
    return (isinstance(value, str)
            and re.fullmatch(r"0x[0-9a-f]{%d}" % digits, value) is not None
            and int(value[2:], 16) != 0)


for span in spans:
    check(isinstance(span, dict), "each exported span must be a JSON object")
    context = span.get("context")
    check(isinstance(context, dict), "missing span context")
    check(valid_id(context.get("trace_id"), 32), "invalid or zero trace ID")
    check(valid_id(context.get("span_id"), 16), "invalid or zero span ID")
    resource = span.get("resource")
    check(isinstance(resource, dict), "missing resource")
    attributes = resource.get("attributes")
    check(isinstance(attributes, dict), "missing resource attributes")
    check(isinstance(attributes.get("service.name"), str), "missing service name")
    check(isinstance(span.get("name"), str), "missing span name")
    check("kind" in span and "parent_id" in span, "missing span kind or parent field")
expected = {
    ("availability-service", "GET /availability"): (None, "SpanKind.SERVER"),
    ("availability-service", "availability.check"): (("availability-service", "GET /availability"), "SpanKind.INTERNAL"),
    ("availability-service", "GET /stock"): (("availability-service", "availability.check"), "SpanKind.CLIENT"),
    ("inventory-service", "GET /stock"): (("availability-service", "GET /stock"), "SpanKind.SERVER"),
    ("inventory-service", "inventory.lookup"): (("inventory-service", "GET /stock"), "SpanKind.INTERNAL"),
}
check(len(spans) == 5, f"expected five spans, found {len(spans)}")
by_key = {}
for span in spans:
    key = (span["resource"]["attributes"]["service.name"], span["name"])
    check(key in expected, f"unexpected service/span pair {key}")
    check(key not in by_key, f"duplicate service/span pair {key}")
    by_key[key] = span
check(set(by_key) == set(expected), "a required service/span pair is missing")
trace_ids = {span["context"]["trace_id"] for span in spans}
check(len(trace_ids) == 1, "spans do not share one trace ID")
span_ids = [span["context"]["span_id"] for span in spans]
check(len(set(span_ids)) == 5, "span IDs are not distinct")
for key, (parent_key, kind) in expected.items():
    span = by_key[key]
    check(span["kind"] == kind, f"incorrect span kind for {key}")
    wanted_parent = None if parent_key is None else by_key[parent_key]["context"]["span_id"]
    check(span["parent_id"] == wanted_parent, f"incorrect parent for {key}")
print("Trace verified: five spans, two services, one trace ID, and complete parent links.")
