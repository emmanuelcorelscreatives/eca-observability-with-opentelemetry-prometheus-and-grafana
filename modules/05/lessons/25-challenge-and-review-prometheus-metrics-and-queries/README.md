# 25. Challenge and review: Prometheus metrics and queries

[Course index](../../../../README.md)

## Learning objective

Correct a request query that uses a mismatched denominator or treats absent samples as zero errors.

## Materials

- [query-review.test.yml](resources/01-query-review.test.yml) — Reproducible PromQL expression tests for the changed route mix and missing-scrape cases. Save this content as query-review.test.yml and run promtool test rules query-review.test.yml in the same directory.
- [query-review-worksheet.txt](resources/02-query-review-worksheet.txt) — Preserve the before-and-after query and verification record, then repeat the review independently for volume, errors, and latency.

- [Clean PromQL test fixture and verified expected results](practice/README.md) — Includes floating-point tolerance and missing-data interpretation.

## Check your understanding

Your queries survive a case that could otherwise produce a reassuring but false result.

## Next lesson

Next, give individual events consistent structure in logs.
