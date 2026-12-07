# Two-service SDK setup — compatible dependency pins

The original SDK1.45.1/Flask-instrumentation0.66b0 pair cannot resolve: they require different exact semantic-conventions versions. This companion corrects **only the Flask instrumentation pin to0.66b1**, matching SDK1.45.1's0.66b1 dependency. The original staged handout is synchronized; do not use a different version merely because an old download says0.66b0.

Use Python3.10+ in an isolated environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

Then follow the original two-terminal Flask commands, using this environment's `python -m flask` instead of a global Flask executable. Use a dedicated local lab and check ports8001/8002 before starting. Do not replace another listener. Windows: create the venv using `py -3` and use `.venv\Scripts\python.exe`.

## In-process checks without listening ports

From this folder, run each in a separate Python process (their provider identities are initialized once per process):

```sh
.venv/bin/python -c 'import orders; r=orders.app.test_client().get("/checkout"); assert r.status_code==200 and r.get_data(as_text=True)=="checkout ready\n"'
.venv/bin/python -c 'import inventory; r=inventory.app.test_client().get("/availability"); assert r.status_code==200 and r.get_data(as_text=True)=="inventory ready\n"'
```

Expected: one server span on stdout for each request, with resource `service.name` respectively `orders-api` and `inventory-api`. Commands assume a POSIX shell; use equivalent quoting or small Python files on Windows. Check response and resource identity, not only that a span exists.

These exact in-process checks and compatible package resolution ran locally. They do **not** test HTTP connectivity, service-to-service context propagation, collector export, backend availability or the whole course stack. Two independent local test-client requests are not one distributed trace.
