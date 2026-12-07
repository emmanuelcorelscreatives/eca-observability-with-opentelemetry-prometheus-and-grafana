# Verify one request across two local services

Use a disposable lab, Python 3.10+ and the supplied SDK/API 1.45.2 pins. This is separate from the SDK 1.45.1 / Flask instrumentation exercise; create a fresh virtual environment. From this folder, install `requirements.txt` in the environment and run `python -m pip check`.

Use the clean files in this folder. With that environment active, start `python -u two_services.py inventory > inventory-spans.txt` in one terminal and `python -u two_services.py availability > availability-spans.txt` in another. Wait for each to report `Ready on …` on stderr. They bind only to `127.0.0.1`. Defaults are 8081 and 8080, respectively. If either is occupied, choose unused ports and set `LAB_INVENTORY_PORT` and `LAB_AVAILABILITY_PORT` consistently in all three shells; do not stop another listener. Use a fresh output directory for each run because redirection overwrites existing captures.

From a third terminal run `python request.py` once, then `python verify_trace.py availability-spans.txt inventory-spans.txt`. The response should be `{"available": true}`. Stop only the two lab processes afterward.

## Expected trace

| Service | Span | Kind | Parent |
|---|---|---|---|
| availability-service | GET /availability | SERVER | none |
| availability-service | availability.check | INTERNAL | availability's SERVER span |
| availability-service | GET /stock | CLIENT | availability.check |
| inventory-service | GET /stock | SERVER | availability's CLIENT span |
| inventory-service | inventory.lookup | INTERNAL | inventory's SERVER span |

All five spans should have the same trace ID and distinct span IDs. Compare IDs and service labels, not the order of emitted entries: nested spans may finish before their parents. A successful response alone does not establish propagation. After a successful run, try the verifier on a **copy** of one span file with a changed parent or trace ID; it should fail. Do not edit the original evidence to make it pass.

This lab was verified with two temporary loopback processes and one real local HTTP request. No collector, backend, remote host, load, or production telemetry was tested. Do not commit raw span dumps from your machine; they can contain runtime metadata. The original handout uses fixed ports; the clean companion adds optional port configuration and a readiness line without changing the trace structure.
