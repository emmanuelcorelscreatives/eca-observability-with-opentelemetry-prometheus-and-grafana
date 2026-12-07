# Run the supplied PromQL expression checks

Use the clean `query-review.test.yml` in this folder, not the prose-wrapped download. It was executed with **promtool 3.16.0**, without starting a Prometheus server. Obtain the official tool for your platform and verify the release checksum/digest before use. From this folder:

```sh
promtool --version
promtool test rules query-review.test.yml
```

Expected: `SUCCESS` for six expression expectations. The fixture has `fuzzy_compare: true`: this allows the final binary mantissa bit to differ in floating-point comparisons. The original fixture failed because the calculated value was10.000000000000002instead of10. That is not a changed error percentage. A negative-control expectation of1instead of10was still rejected. Do not round inputs or relax tolerances to hide a real population mismatch.

## Interpret the results

At minute5, checkout receives9successes plus1error per minute, while health contributes90successes. Dividing checkout errors by **all** API requests incorrectly yields1% for the checkout question. Matching the checkout population in numerator and denominator yields10%.

At minute12 there are no request counter samples in the window and `up` is0. The whole-expression `or vector(0)` creates a numeric zero even though there is no measured request denominator. The corrected expression has **no result**, not a proven zero error rate. Its numerator-only fallback still requires a measured denominator.

This test verifies synthetic PromQL evaluation, not metric names/labels in your service, collection health, UI behavior, staleness during every failure mode or production error rate. The scalar aggregate expression is not automatically suitable for a per-route/per-instance breakdown: validate label alignment and missing-series semantics for that design separately. Preserve the original query and recorded outcomes in the supplied review worksheet.
