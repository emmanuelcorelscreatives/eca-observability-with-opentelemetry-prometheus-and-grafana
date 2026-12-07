# Sampling evidence: keep the population denominator

Python3.10+ standard library only. Run the clean source copy here:

```sh
python3 sampling_evidence.py complete
python3 sampling_evidence.py sampled
```

The program constructs **twenty fictional requests**, with four errors at04,07,13,17. Complete therefore reports20requests/4errors. The retained trace set is01,06,11,16 (four rows, zero errors). Logs retain04,10,16 (three rows, one error). The only shared ID is16. Request07failed but is absent from both partial views.

## Explain before reading the answer

- Does zero trace errors mean no request failed? **No.** The script's known population has4/20errors despite0/4in the retained traces.
- Is the log error share1/3the population error rate? **No.** It describes those three retained rows, not the full population.
- Can missing07be inferred successful? **No.** Absence is not an outcome. The known full fixture, not the partial lists, establishes its error.
- Can you estimate a production error rate from this sampling demonstration? **No.** The deterministic modulo filters illustrate limited coverage; no random sampling design or unbiased estimator is supplied.

These lists are generated in-process, not downloaded traces/logs, actual OpenTelemetry sampling configuration or a live telemetry completeness audit. The complete view is known only because this small exercise defines it; in production establish the authoritative request count and retention/coverage boundaries separately. A shared ID can support correlation within these records, not arbitrary authentication or causality claims.
