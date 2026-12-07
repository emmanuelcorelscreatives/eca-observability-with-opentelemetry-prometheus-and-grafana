# 11. Attributes

[Course index](../../../../README.md)

## Learning objective

Select bounded, safe span attributes that aid diagnosis without exposing customer secrets.

## Materials

- [attributes_demo.py](resources/01-attributes_demo.py) — Runnable Python example for choosing bounded span attributes and checking ordinary and unexpected inputs in console-exported spans.

- [Runnable setup and verified expected output](practice/README.md) — Isolated in-process checks, not collector or network validation.

## Check your understanding

The spans carry useful context without relying on secrets or unbounded fields.

## Next lesson

Next, assemble the instrumentation into one complete two-service trace.

## Python source files

These copies remove the download wrapper from the supplied Python source. Syntax is checked; dependencies, fixtures and runtime behavior still require the lesson-specific checks. Read the resource instructions before running anything.

- [attributes_demo.py](practice/attributes_demo.py)
