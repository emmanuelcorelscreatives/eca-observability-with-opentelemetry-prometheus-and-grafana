# 38. Baseline workload

[Course index](../../../../README.md)

## Learning objective

Define repeatable requests and test conditions for a before-and-after latency comparison.

## Materials

- [baseline.js](resources/01-baseline.js.txt) — Executable k6 recipe for a fixed 4-to-1 mix of two safe GET inputs.
- [baseline-commands](resources/02-baseline-commands.txt) — Bash sequence for entering real staging URLs and capturing two separate baseline windows.
- [baseline-notes.txt](resources/03-baseline-notes.txt) — Record request inputs, controlled conditions, actual results, and rules for a valid later comparison.

## Runnable companion

- [Setup, failure gates and verified expectations](practice/README.md)

## Check your understanding

You have test conditions that make a later comparison meaningful.

## Next lesson

Next, break down where time is spent along the slow request.
