# Trace context across boundaries

Use an isolated Node.js 24 environment (verified on 24.22.3). The three direct dependencies in `package.json` are pinned. From this folder run `npm install --ignore-scripts`; do not use `--force` or `--legacy-peer-deps` to bypass a dependency conflict. No production packages are needed. Do not commit `node_modules` or raw console output, which can contain host and process metadata.

The supplied `instrumentation.js` and `demo.js` are clean copies of the handout code. The optional two-process HTTP exercise uses only an authorized disposable lab. Check local ports 8080 and 8081 first; do not replace another listener. Follow the handout's startup/request instructions and stop only your lab processes when finished. For the controlled missing-context exercise, work in a disposable copy and remove only the queue metadata injection, not the HTTP propagation. Do not expose either listener to other machines.

The verified SDK exporter uses `parentSpanContext.spanId`, not `parentId`. Parent equality and trace equality answer different questions:

| Child | Trace ID should match | Parent span ID should equal |
|---|---|---|
| `price` | `checkout.traceId` | `checkout.id` |
| `send-receipt` | `price.traceId` | `price.id` |

Correlate a single fresh request and its corresponding queued job. A shared trace ID alone does not prove correct parentage. With only queue injection omitted, the HTTP relationship should remain intact; the worker lacks an extracted parent. Keep actual observations separate from this prediction.

The compatible packages, exporter field names, and `inject`/`extract` behavior with a populated or empty carrier were checked in an isolated process. The full two-listener exercise and timer-based worker were **not** executed. In-process checks are not a distributed trace or a complete privacy verification.
