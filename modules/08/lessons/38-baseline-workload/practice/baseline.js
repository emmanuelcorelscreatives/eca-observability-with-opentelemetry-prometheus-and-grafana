import http from 'k6/http';
import { check } from 'k6';
import exec from 'k6/execution';
import { Trend } from 'k6/metrics';

if (!__ENV.URL_A || !__ENV.URL_B) {
  throw new Error('Set URL_A and URL_B to two staging GET URLs');
}

const primaryMs = new Trend('primary_ms', true);
const alternateMs = new Trend('alternate_ms', true);

export const options = {
  discardResponseBodies: true,
  thresholds: {
    checks: ['rate==1'],
    http_req_failed: ['rate==0'],
    dropped_iterations: ['count==0'],
  },
  summaryTrendStats: ['avg', 'med', 'p(95)'],
  scenarios: {
    baseline: {
      executor: 'constant-arrival-rate',
      rate: 5,
      timeUnit: '1s',
      duration: __ENV.WINDOW || '2m',
      preAllocatedVUs: 20,
      maxVUs: 20,
    },
  },
};

export default function () {
  const primary = exec.scenario.iterationInTest % 5 !== 4;
  const response = http.get(primary ? __ENV.URL_A : __ENV.URL_B, {
    redirects: 0,
    tags: { variant: primary ? 'primary' : 'alternate' },
  });

  check(response, { 'status is 200': (r) => r.status === 200 });
  (primary ? primaryMs : alternateMs).add(response.timings.duration);
}
