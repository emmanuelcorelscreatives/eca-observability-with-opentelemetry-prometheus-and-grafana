"""Synthetic verifier regression tests; no SDK, listener or backend required."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


def fixture():
    layout = [
        ('availability-service', 'GET /availability', 'SpanKind.SERVER', None),
        ('availability-service', 'availability.check', 'SpanKind.INTERNAL', 0),
        ('availability-service', 'GET /stock', 'SpanKind.CLIENT', 1),
        ('inventory-service', 'GET /stock', 'SpanKind.SERVER', 2),
        ('inventory-service', 'inventory.lookup', 'SpanKind.INTERNAL', 3),
    ]
    return [dict(resource={'attributes': {'service.name': service}}, name=name,
                 kind=kind, context={'trace_id': '0x' + '1' * 32,
                                     'span_id': f'0x{i + 1:016x}'},
                 parent_id=None if parent is None else f'0x{parent + 1:016x}')
            for i, (service, name, kind, parent) in enumerate(layout)]


class TraceVerifierTests(unittest.TestCase):
    def verify(self, spans, success=False, raw=None):
        # This test directory is created beside the test, never in a shared lab.
        with tempfile.TemporaryDirectory(prefix='.trace-test-', dir=HERE) as tmp:
            first, second = Path(tmp) / 'availability.json', Path(tmp) / 'inventory.json'
            first.write_text(raw if raw is not None else '\n'.join(
                json.dumps(span, indent=2) for span in spans[:3]), encoding='utf-8')
            second.write_text('\n'.join(json.dumps(span) for span in spans[3:]), encoding='utf-8')
            result = subprocess.run([sys.executable, '-O', str(HERE / 'verify_trace.py'),
                                     str(first), str(second)], capture_output=True,
                                    text=True, timeout=5)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        self.assertIn('Trace verified:' if success else 'Trace check failed:',
                      result.stdout if success else result.stderr)

    def test_valid_nested_spans_and_finish_order(self):
        spans = fixture()
        self.verify(spans, success=True)
        self.verify(list(reversed(spans)), success=True)

    def test_invalid_identifiers_even_when_shared_or_parent_consistent(self):
        for field, digits in [('trace_id', 32), ('span_id', 16)]:
            for value in [None, 1, [], {}, '', '0x' + '0' * digits,
                          '0x' + '1' * (digits - 1), '0x' + '1' * (digits + 1),
                          '0x' + 'g' * digits, '1' * digits]:
                with self.subTest(field=field, value=value):
                    spans = fixture()
                    if field == 'trace_id':
                        for span in spans:
                            span['context'][field] = copy.deepcopy(value)
                    else:
                        spans[0]['context'][field] = value
                        spans[1]['parent_id'] = value
                    self.verify(spans)

    def test_identity_and_topology_negatives(self):
        mutations = [
            lambda s: s[1].update(parent_id=None),
            lambda s: s[0].update(parent_id='0x0000000000000002'),
            lambda s: s[3].update(kind='SpanKind.INTERNAL'),
            lambda s: s[4]['context'].update(trace_id='0x' + '2' * 32),
            lambda s: s[4]['context'].update(span_id=s[3]['context']['span_id']),
            lambda s: s[4].update(name=s[3]['name']),
            lambda s: s[4]['resource']['attributes'].update({'service.name': 'other'}),
            lambda s: s.pop(),
            lambda s: s.append(copy.deepcopy(s[0])),
        ]
        for mutation in mutations:
            spans = fixture()
            mutation(spans)
            self.verify(spans)

    def test_malformed_structure_fails_cleanly(self):
        for field in ('context', 'resource', 'name', 'kind', 'parent_id'):
            spans = fixture()
            del spans[0][field]
            self.verify(spans)
        for value in [None, [], 0, 'span']:
            spans = fixture()
            spans[0] = value
            self.verify(spans)
        for resource in [None, [], {'attributes': None}, {'attributes': []},
                         {'attributes': {'service.name': []}}]:
            spans = fixture()
            spans[0]['resource'] = resource
            self.verify(spans)
        self.verify(fixture(), raw='{broken')
        self.verify([], raw='')


if __name__ == '__main__':
    unittest.main(verbosity=2)
