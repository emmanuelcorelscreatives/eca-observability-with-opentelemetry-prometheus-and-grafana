# 40. Controlled fix

[Course index](../../../../README.md)

## Learning objective

Apply one targeted change and compare the result under equivalent test conditions.

## Materials

- [controlled_fix.py](resources/01-controlled_fix.py) — Run a reversible local checkout example, collect identical before-and-after request samples, and compare successful responses.
- [comparison_notes.txt](resources/02-comparison_notes.txt) — Keep the change, matched test conditions, observations, and remaining uncertainty together without inventing results.

- [Comparison input checks, sign conventions and lab limits](practice/README.md) — Offline comparison validation does not start the server.

## Check your understanding

You have a controlled way to test whether the suspected cause mattered.

## Next lesson

Next, weigh the telemetry needed for that investigation against its cost.

## Python source files

These copies remove the download wrapper from the supplied Python source. Syntax is checked; dependencies, fixtures and runtime behavior still require the lesson-specific checks. Read the resource instructions before running anything.

- [controlled_fix.py](practice/controlled_fix.py)
