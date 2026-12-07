#!/usr/bin/env bash
# Run only against your own approved staging endpoints. No default target.
set -euo pipefail
command -v k6 >/dev/null
k6 version
read -r -p 'Primary safe staging GET URL: ' URL_A
read -r -p 'Alternate safe staging GET URL: ' URL_B
export URL_A URL_B
for url in "$URL_A" "$URL_B"; do
  case "$url" in http://*|https://*) ;; *) echo 'Two complete HTTP(S) URLs required' >&2; exit 2 ;; esac
done
# Fresh directory: do not overwrite earlier evidence, even after a failed run.
out=$(mktemp -d ./baseline-run.XXXXXX)
printf 'Evidence directory: %s\n' "$out"
run() {
  date -u '+%Y-%m-%dT%H:%M:%SZ' > "$out/$1.start.txt"
  k6 run --no-usage-report -e "WINDOW=$2" baseline.js 2>&1 | tee "$out/$1.txt"
  date -u '+%Y-%m-%dT%H:%M:%SZ' > "$out/$1.end.txt"
}
run warmup-1 30s
run baseline-1 2m
run warmup-2 30s
run baseline-2 2m
