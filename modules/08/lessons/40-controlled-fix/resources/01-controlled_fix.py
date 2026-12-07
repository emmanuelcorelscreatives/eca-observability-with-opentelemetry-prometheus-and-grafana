Observability with OpenTelemetry, Prometheus and Grafana — Lesson 40: Controlled fix
Resource: controlled_fix.py
Purpose: Run a reversible local checkout example, collect identical before-and-after request samples, and compare successful responses.

import csv
import json
import math
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

HOST = "127.0.0.1"
PORT = 8765
BASE = f"http://{HOST}:{PORT}"
WARMUPS = 5
SAMPLES = 40
EXPECTED = {"available": True, "shipping_cents": 500}


def fetch(path):
    with urlopen(BASE + path, timeout=3) as response:
        return json.load(response)


class Handler(BaseHTTPRequestHandler):
    mode = "serial"

    def send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/inventory":
            time.sleep(0.08)
            self.send_json({"available": True})
        elif self.path == "/shipping":
            time.sleep(0.12)
            self.send_json({"shipping_cents": 500})
        elif self.path == "/checkout":
            try:
                if self.mode == "serial":
                    inventory = fetch("/inventory")
                    shipping = fetch("/shipping")
                else:
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        inventory_job = pool.submit(fetch, "/inventory")
                        shipping_job = pool.submit(fetch, "/shipping")
                        inventory = inventory_job.result()
                        shipping = shipping_job.result()
                self.send_json({**inventory, **shipping})
            except Exception:
                self.send_json({"error": "dependency_failure"}, 502)
        else:
            self.send_json({"error": "not_found"}, 404)

    def log_message(self, format, *args):
        pass


def serve(mode):
    if mode not in ("serial", "parallel"):
        raise SystemExit("mode must be serial or parallel")
    Handler.mode = mode
    with ThreadingHTTPServer((HOST, PORT), Handler) as server:
        print(f"mode={mode}; listening at {BASE}/checkout", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped", flush=True)


def request():
    started = time.perf_counter_ns()
    try:
        with urlopen(BASE + "/checkout", timeout=5) as response:
            status = response.status
            body = response.read()
    except HTTPError as error:
        status = error.code
        body = error.read()
    except URLError as error:
        raise SystemExit(f"request could not reach server: {error}")
    elapsed_ms = (time.perf_counter_ns() - started) / 1_000_000
    try:
        payload = json.loads(body)
    except (ValueError, UnicodeDecodeError):
        payload = None
    match = int(status == 200 and payload == EXPECTED)
    return {"duration_ms": f"{elapsed_ms:.3f}", "status": status, "match": match}


def measure(filename):
    for _ in range(WARMUPS):
        row = request()
        if not row["match"]:
            raise SystemExit(f"warm-up response failed: {row}")
    rows = [request() for _ in range(SAMPLES)]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["duration_ms", "status", "match"])
        writer.writeheader()
        writer.writerows(rows)
    bad = sum(not row["match"] for row in rows)
    print(f"saved {len(rows)} measured requests to {filename}; nonmatching responses={bad}")


def load_valid(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["duration_ms", "status", "match"]:
            raise SystemExit(f"comparison blocked: {filename} has an unexpected schema")
        rows = list(reader)
    if len(rows) != SAMPLES or any(
        None in row or None in row.values()
        or row["status"] != "200" or row["match"] != "1"
        for row in rows
    ):
        raise SystemExit(f"comparison blocked: {filename} has a missing or nonmatching request")
    try:
        values = [float(row["duration_ms"]) for row in rows]
    except (TypeError, ValueError):
        raise SystemExit(f"comparison blocked: {filename} has a nonnumeric duration")
    if any(not math.isfinite(value) or value < 0 for value in values):
        raise SystemExit(f"comparison blocked: {filename} requires finite nonnegative durations")
    return sorted(values)


def compare(before_file, after_file):
    before = load_valid(before_file)
    after = load_valid(after_file)
    for label, values in (("before", before), ("after", after)):
        median = statistics.median(values)
        p95 = values[math.ceil(0.95 * len(values)) - 1]
        print(f"{label}: requests={len(values)} median_ms={median:.3f} p95_ms={p95:.3f}")
    for name, statistic in (("median", statistics.median),
                            ("p95", lambda values: values[math.ceil(0.95 * len(values)) - 1])):
        first = statistic(before)
        second = statistic(after)
        percent = f"{(second - first) / first * 100:+.1f}%" if first > 0 else "not defined (zero baseline)"
        print(f"{name} change_ms={second - first:+.3f} change_percent={percent}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "serve":
        serve(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "measure":
        measure(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == "compare":
        compare(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit("usage: controlled_fix.py serve serial|parallel; measure FILE; compare BEFORE AFTER")



Verified course plan date: 2026-11-04