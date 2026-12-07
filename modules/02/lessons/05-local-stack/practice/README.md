# Verified local-stack configuration boundaries

The lesson5 source release **3.1.0** was inspected at upstream commit
`dedc0178918e260823323b8d95005a8cb924b007`. Git checkout does not itself pin runtime
images: its original `.env` uses `DEMO_VERSION=latest`. Retain the course's two
explicit overrides (`DEMO_VERSION=3.1.0`, `IMAGE_VERSION=3.1.0`) in your own
`.env.override`; do not overwrite existing approved values blindly.

Actual standalone Docker Compose5.8.1 resolved the exact core+observability+extras
file list successfully without a Docker daemon. It contains25services, including
18demo images tagged3.1.0. Image manifests, pulls, build artifacts, startup,
resource consumption, browser routes and end-to-end telemetry were **not** tested.
Tags are version identifiers, not immutable image digests.

## Capacity and security before startup

This configuration declares approximately6.66GiB of aggregate container memory
limits, not the older3GB estimate. Limits are not a measured minimum or guarantee;
provide OS/Docker/initialization headroom and check actual disk requirements.
Do not start this stack on Studio or a shared production host. Its default port
mappings do not bind exclusively to loopback. The Collector mounts the host root
filesystem and Docker socket; read-only mounting of the socket does not make
Docker API access harmless. Use a disposable trusted workstation/VM, approved
network isolation/firewall and synthetic data; never expose this demo publicly.
The stack also includes its own load generator, so background load is not zero.

## Do not mix browser and telemetry endpoints

The saved frontend-proxy URL serves the store on8080 and proxies `/grafana/`,
`/jaeger/`, `/feature` and `/otlp-http/` paths. Prometheus publishes9090.
Grafana's container port3000 is **not** a fixed host3000 mapping here. Likewise
Collector4318 is dynamically published to a host port, not fixed host4318.
From the cloned demo root, discover it with the same environment/file context:

```sh
docker compose --env-file .env --env-file .env.override -f compose.yaml -f compose.observability.yaml -f compose.extras.yaml port otel-collector 4318
```

Use the actual host mapping for a host-based SDK's `/v1/traces` exporter URL.
Do not confuse HTTP4318 with gRPC4317. A separately started Collector in a later
lesson is another lab, not proof this Compose port has changed. Similarly the
lesson35 standalone `localhost:3000` dashboard URL is an example environment,
not a verified route in this demo.

## Failure-exercise prerequisite (lesson44)

The pinned source defines `paymentUnreachable` with off=false, on=true and
default off. Its checkout code switches the payment client to `badAddress:50051`
when on. That source inspection supports the intended exercise mechanism; it
is **not** an observed store outcome, timeout duration, span/error text, log,
missing-server trace or successful recovery. Record your own off/on/off attempts
using the original failure-exercise record, keep other flags fixed, and restore
off afterward. Do not claim a runtime test merely because the flag exists.
