# Diagnose the missing worker parent

Use a dedicated local lab and a fresh Python 3.10+ virtual environment. Install `requirements.txt` and run `python -m pip check`. The previous lesson's SDK-only environment does **not** include Flask, Requests, or their instrumentation. This challenge uses a separate, tested package set.

Start `python -u inventory.py` and then `python -u checkout.py` in separate terminals. Wait for each readiness message. Both bind only to loopback. Defaults are inventory 8001 and checkout 8000. If either is occupied, use unused port numbers through `LAB_INVENTORY_PORT` and `LAB_CHECKOUT_PORT`; the checkout process also needs the inventory port. Stop only your own processes. Retain separate captures if redirecting output, and use the commands and evidence worksheet from the lesson. For the repaired run, stop your checkout process and start `python -u checkout_repaired.py` instead.

For each fresh request, record the response, trace IDs and parent span IDs. Do not compare a mix of several requests. The three verified conditions were:

| Run | Response | Trace structure |
|---|---|---|
| Direct | HTTP 200, `{"accepted": true}` | Six spans in one trace |
| Thread, missing context | Same response | Six spans split across two traces. The reservation starts a new root; its HTTP call and inventory work still follow it. |
| Thread, copied context | Same response | Six spans in one trace. The reservation is a child of dispatch. |

The complete parent chain is checkout SERVER → dispatch INTERNAL → reservation INTERNAL → POST CLIENT → inventory SERVER → stock-check INTERNAL. Compare the actual parent IDs, not the order of printed spans. The uncorrected companion explicitly runs its worker in an empty context so the failure case does not depend on a Python build's default thread-context inheritance. The repair copies the context inside dispatch, before starting the thread, and enters that copy once in the worker. The companion also adds configurable loopback ports and readiness output.

All three conditions were tested with actual HTTP requests to short-lived local processes. No collector, real inventory, network deployment, separate job queue or production instrumentation was tested. Copying context into one thread does not transport it to a different process; that requires explicit propagation. A correct trace does not prove fault handling, concurrency safety or successful real fulfillment. Preserve only appropriate evidence; do not commit raw terminal output with host metadata.
