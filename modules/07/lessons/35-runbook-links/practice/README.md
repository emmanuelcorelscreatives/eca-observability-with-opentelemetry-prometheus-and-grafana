# Serve the actual runbook page (lesson 35)

The handout contains a prose header/footer around HTML. Do not rename that entire
handout to `.html`: use the clean [runbook page](runbooks/checkout-latency.html).
The markup between the original doctype and closing html tag is preserved exactly.

From this `practice` directory on your own workstation:

```sh
python3 -m http.server 8088 --bind 127.0.0.1 --directory runbooks
```

Windows with the Python launcher: replace `python3` with `py`. Keep the terminal
running, then open `http://127.0.0.1:8088/checkout-latency.html`. In another terminal:

```sh
curl -I http://127.0.0.1:8088/checkout-latency.html
```

Expect HTTP 200, HTML content type, the Checkout latency title, payments-platform
owner, First action, and Record before changing anything. A nonexistent page must
return 404, not a successful page. Stop with Ctrl+C after use. Use another free
port and update the tested URL if 8088 is occupied; never stop an unrelated service.

## Match the real environment, not just a successful HTTP response

The embedded Service Overview link is the saved lesson's **example**, not a
provisioned dashboard. It uses localhost:3000, dashboard UID `service-overview`,
and `var-service=checkout-api`. Copy your real dashboard URL, confirm the actual
title/service selection, and replace the link for your environment. A 200 on the
runbook does **not** prove that dashboard, panels, trace drill-down, or Grafana rule
exists. Never paste an administrative token or secret into the link.

Set the saved alert's `runbook_url` **annotation**, not a routing label, to the
address you actually tested. Localhost is the browser's machine: this loopback
server is appropriate for a single-workstation lab, not a remote on-call team.
Use an approved shared location for real responders; do not expose the ad-hoc
server publicly. Confirm the full alert → runbook → dashboard → trace path in your
own authorized lab before marking the original checklist complete.

Local verification served this exact page, checked GET bytes/MIME, HEAD and 404,
and parsed the example link. It did not open Grafana or verify a notification.
