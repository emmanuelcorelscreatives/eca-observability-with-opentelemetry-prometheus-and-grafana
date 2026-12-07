# Processor lab: clean configuration and sample

Use the three files here, not the prose-wrapped `.yaml`/`.json` handouts. The baseline and processed configurations were accepted by the official **core Collector 0.164.0** native `validate` command. The release manifest includes filter, resource and batch processors; do not assume older distributions have the same component set. The binary download used for validation matched its published release asset SHA256 digest.

1. Copy `processor-lab-baseline.yaml` to a disposable working file named `processor-lab.yaml` (keep the supplied processed candidate elsewhere).
2. Follow the original Docker command sheet with the pinned0.164.0image, authorized local Docker access, clean input files and an unused loopback4318port. Do not replace another listener or use production telemetry. The receiver binds all interfaces **inside the container**; the original host port publication is loopback-only. Do not run this receiver unmodified on an exposed host.
3. Send `sample-traces.json` exactly as supplied. Inspect three original spans: GET /checkout, POST /reserve and separate GET /healthz. The checkout parent and child share a trace; health has another trace.
4. Stop only your lab container. Replace the working YAML with the supplied processed candidate, restart and send the same sample. Wait for the batch timeout and inspect actual output.

## Expected processed result and verified local cases

Only GET /healthz with `service.name=checkout-api` should be filtered. GET /checkout and its POST /reserve child should retain their IDs/relationship. `deployment.environment.name=local` should be inserted if absent, not overwrite an existing value. Batch size3is a trigger, not a promise of exactly3spans; with two survivors the2second timeout can flush a smaller batch.

The native core Collector0.164.0 was also run in three disposable local processes, with only the receiver address changed to an unused loopback port. Each accepted the OTLP/HTTP sample with HTTP200 and no rejected spans. Baseline exported all three spans without the environment attribute. Processed exported only the checkout parent/child, retained their exact trace/span/parent IDs, inserted `local`, and flushed the two surviving spans after roughly the2second timeout despite the size trigger3. A third input with an existing environment value retained that value rather than overwriting it. All three own processes were stopped afterward.

These are actual native Collector results for the supplied synthetic sample, not Docker-image execution, production telemetry or a general throughput/durability/privacy test. Raw native output and timing may differ by environment. Run your own checks and retain receiver response and exported IDs before marking your Docker exercise complete. A validated configuration by itself remains weaker than those observations.
