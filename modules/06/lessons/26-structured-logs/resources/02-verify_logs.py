Observability with OpenTelemetry, Prometheus and Grafana — Lesson 26: Structured logs
Resource: verify_logs.py
Purpose: Parse the three captured runs and check their shared schema, event order, severity, and duration types.

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

FIELDS = {
    "timestamp", "severity", "service", "event",
    "route", "outcome", "duration_ms",
}
EXPECTED = {
    "normal": [
        ("checkout.started", "INFO", "started"),
        ("inventory.lookup_completed", "INFO", "ok"),
        ("checkout.completed", "INFO", "ok"),
    ],
    "slow": [
        ("checkout.started", "INFO", "started"),
        ("inventory.lookup_slow", "WARNING", "slow"),
        ("checkout.completed", "INFO", "ok"),
    ],
    "failed": [
        ("checkout.started", "INFO", "started"),
        ("inventory.lookup_failed", "ERROR", "failed"),
        ("checkout.failed", "ERROR", "failed"),
    ],
}


def reject_constant(value):
    raise ValueError(f'Non-finite JSON constant: {value}')


def no_duplicate_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON field: {key}')
        result[key] = value
    return result


def check(path, condition):
    if condition not in EXPECTED:
        raise ValueError('Unknown exercise condition')
    records = [json.loads(line, parse_constant=reject_constant,
                          object_pairs_hook=no_duplicate_fields)
               for line in Path(path).read_text(encoding='utf-8').splitlines()]
    if len(records) != 3:
        raise ValueError(f'{path}: expected three records')
    previous = None
    for i, (record, expected) in enumerate(zip(records, EXPECTED[condition])):
        if not isinstance(record, dict) or set(record) != FIELDS:
            raise ValueError(f'{path}: field mismatch')
        if record['service'] != 'checkout-api' or record['route'] != '/checkout':
            raise ValueError(f'{path}: service or route mismatch')
        actual = (record['event'], record['severity'], record['outcome'])
        if actual != expected:
            raise ValueError(f'{path}: unexpected event, severity or outcome')
        stamp = record['timestamp']
        if not isinstance(stamp, str) or not stamp.endswith('Z'):
            raise ValueError(f'{path}: expected UTC timestamp ending in Z')
        at = datetime.fromisoformat(stamp[:-1] + '+00:00')
        if at.utcoffset() != timezone.utc.utcoffset(at) or (previous is not None and at < previous):
            raise ValueError(f'{path}: UTC timestamps not in recorded order')
        previous = at
        duration = record['duration_ms']
        if i == 0:
            if duration is not None:
                raise ValueError(f'{path}: start duration must be null')
        elif type(duration) not in (int, float) or not math.isfinite(duration) or duration < 0:
            raise ValueError(f'{path}: invalid duration')
    print(f'{path}: {len(records)} records checked')


def main():
    if len(sys.argv) != 4:
        raise SystemExit('Usage: python3 verify_logs.py normal.jsonl slow.jsonl failed.jsonl')
    try:
        for filename, condition in zip(sys.argv[1:], ('normal', 'slow', 'failed')):
            check(filename, condition)
    except (OSError, ValueError, OverflowError) as error:
        raise SystemExit(str(error))


if __name__ == '__main__':
    main()

Verified course plan date: 2026-11-04