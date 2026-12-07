# 10. Context propagation

[Course index](../../../../README.md)

## Learning objective

Preserve trace context across an HTTP call and a background-work boundary.

## Materials

- [Context propagation demonstration](resources/01-Context-propagation-demonstration.txt) — Runnable, two-process example for checking HTTP and background-job parentage.

- [Pinned JavaScript setup and parentage checks](practice/README.md) — Clean files and evidence limits for comparing trace IDs and parent span IDs.

## Check your understanding

You can check whether work on either side of a boundary belongs to the same trace.

## Next lesson

Next, add useful context without exposing sensitive or unbounded values.
