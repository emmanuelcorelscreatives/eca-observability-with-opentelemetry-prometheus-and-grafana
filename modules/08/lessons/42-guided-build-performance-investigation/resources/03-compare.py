Observability with OpenTelemetry, Prometheus and Grafana — Lesson 42: Guided build: Performance investigation
Resource: compare.py
Purpose: Check comparability and calculate before-and-after client latency from saved observations.

"""Validate the lesson's two 50-request CSV runs; report descriptive percentiles."""
import csv
from datetime import datetime, timezone
import math
import re
import sys

FIELDS = ['timestamp_utc', 'status', 'body_sha256', 'elapsed_ms']


def load(path):
    with open(path, newline='', encoding='utf-8') as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != FIELDS:
            raise ValueError(f'{path}: unexpected measurement schema')
        rows = list(reader)
    if len(rows) != 50 or any(None in r or None in r.values() or r['status'] != '200' for r in rows):
        raise ValueError(f'{path}: expected 50 complete successful measurements')
    fingerprints = {r['body_sha256'] for r in rows}
    if len(fingerprints) != 1 or not re.fullmatch(r'[0-9a-f]{64}', next(iter(fingerprints))):
        raise ValueError(f'{path}: response body hashes invalid or inconsistent')
    last = None
    for row in rows:
        elapsed = float(row['elapsed_ms'])
        if not math.isfinite(elapsed) or elapsed < 0:
            raise ValueError(f'{path}: elapsed_ms must be finite and nonnegative')
        at = datetime.fromisoformat(row['timestamp_utc'].replace('Z', '+00:00'))
        if at.tzinfo is None or at.utcoffset() != timezone.utc.utcoffset(at):
            raise ValueError(f'{path}: timestamp_utc must contain an explicit UTC offset')
        if last is not None and at < last:
            raise ValueError(f'{path}: timestamps are not in recorded order')
        last = at
    return rows, next(iter(fingerprints))


def nearest_rank(rows, percent):
    if not rows or not 0 < percent <= 100:
        raise ValueError('Percentile requires observations and a percent in (0,100]')
    values = sorted(float(row['elapsed_ms']) for row in rows)
    return values[math.ceil(percent * len(values) / 100) - 1]


def improvement(before, after):
    return 100 * (before - after) / before if before > 0 else None


def main():
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python3 compare.py before.csv after.csv')
    try:
        before, first_hash = load(sys.argv[1])
        after, second_hash = load(sys.argv[2])
        if first_hash != second_hash:
            raise ValueError('Before and after response bodies differ')
        start_after = datetime.fromisoformat(after[0]['timestamp_utc'].replace('Z', '+00:00'))
        end_before = datetime.fromisoformat(before[-1]['timestamp_utc'].replace('Z', '+00:00'))
        if start_after < end_before:
            raise ValueError('After run begins before the before run ends; inspect run labels/windows')
    except (OSError, ValueError, OverflowError) as error:
        raise SystemExit(str(error))
    print('Checked: 50 successful measurements per run; matching response-body hashes')
    for percent in (50, 95):
        old = nearest_rank(before, percent)
        new = nearest_rank(after, percent)
        gain = improvement(old, new)
        label = f'{gain:.1f}%' if gain is not None else 'not defined (zero baseline)'
        print(f'p{percent} ms: before={old:.3f} after={new:.3f} improvement={label}')
    print(f"Before window (UTC): {before[0]['timestamp_utc']} to {before[-1]['timestamp_utc']}")
    print(f"After window (UTC):  {after[0]['timestamp_utc']} to {after[-1]['timestamp_utc']}")
    print('Limit: valid CSVs and equal bodies do not establish equal workloads, stable conditions or causal improvement.')


if __name__ == '__main__':
    main()

Verified course plan date: 2026-11-04