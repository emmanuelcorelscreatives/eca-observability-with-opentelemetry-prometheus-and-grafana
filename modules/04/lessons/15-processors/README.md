# 15. Processors

[Course index](../../../../README.md)

## Learning objective

Apply deliberate batching, enrichment and filtering choices to the pipeline.

## Materials

- [processor-lab-baseline.yaml](resources/01-processor-lab-baseline.yaml) — Direct receiver-to-debug configuration for inspecting the sample before processing.
- [processor-lab.yaml](resources/02-processor-lab.yaml) — Complete processed configuration; use the baseline resource as this file’s initial contents, then replace it with these contents for the second run.
- [sample-traces.json](resources/03-sample-traces.json) — Fixed OTLP/HTTP JSON input with a checkout parent, its child span, and an independent health-check span.
- [processor-lab-commands](resources/04-processor-lab-commands.txt) — Repeat the same send against the baseline and processed configurations.
- [processor-decision-check](resources/05-processor-decision-check.txt) — Record the intended effect of each processor against observations from the two runs.

- [Clean YAML/JSON and validated setup](practice/README.md) — Native configuration acceptance checked; runtime effects require observation.

## Check your understanding

The pipeline’s processing choices now have a visible purpose.

## Next lesson

Next, bound the resources that pipeline work can consume.
