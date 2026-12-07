# Review a mismatched performance claim

Python3.10+ standard library only. Use the clean `performance_review.py` here; the original resource download is a handout wrapper. The program runs an in-process **sleep-based simulation**, not an application, HTTP workload, collector, tracing backend or production benchmark.

In a new disposable output directory, run the script by its actual path:

```sh
python3 /path/to/this/practice/performance_review.py
```

Replace that path with your local file location. The current directory receives `review_results.csv` and `review_report.txt`; existing names are overwritten. Keep each run in a separate directory and preserve surprising results. No special permissions or package installation are needed.

## Check the records before accepting the conclusion

- Three groups: baseline/expanded, candidate/standard, candidate/expanded.
- Three repetitions,25measured calls per group per repetition: **75per group,225CSV rows total**. Five warmup calls precede each group in each repetition and do not enter the CSV.
- Every row records run ID, version, profile, environment, worker count, repetition, sample, status and duration. Expected status here is `ok`; an implementation-dependent sleep duration is not a fixed expected value.
- For each group sort all75measured durations; nearest-rank p95 is rank72 (`ceil(.95×75)`). The script pools repetitions; it does not report confidence bounds or prove run-to-run stability.
- The draft compares baseline/expanded with candidate/standard. It changes **both version and input profile**, so its apparent difference cannot be attributed to the version alone.
- The corrected comparison keeps expanded input on both sides. Percent change is `(candidate−baseline)/baseline×100`; a negative value means lower latency in this simulation. It is not a guaranteed result on your machine, a service-level improvement or permission to deploy.

## Write your revision

Use the adjacent original performance-claim worksheet. State the discarded mismatched claim, the input change, the revised matched result, exact windows/run ID and limitations. The groups run sequentially in a fixed order; matching the profile does not remove machine drift, scheduling or order effects. No randomization, failure-load test or real service semantic validation is supplied. Record uncertainty rather than inventing acceptance or interpreting a synthetic sleep change as a customer outcome.

The local verification checked actual generated CSV/report contents and independently recomputed each p95. It did not require a faster candidate to pass: honest output is required even if your candidate is not lower. Do not copy someone else's measured durations into your own evidence.
