# 26. Structured logs

[Course index](../../../../README.md)

## Learning objective

Emit consistent log fields and severity for selected application events.

## Materials

- [structured_logs.py](resources/01-structured_logs.py) — Runnable structured-log example for normal, slow, and unavailable checkout conditions.
- [verify_logs.py](resources/02-verify_logs.py) — Parse the three captured runs and check their shared schema, event order, severity, and duration types.
- [Run commands](resources/03-Run-commands.txt) — Reproduce each condition and check the emitted records.
- [Implementation references](resources/04-Implementation-references.txt) — Technical grounding for the runnable exercise.

- [Runnable setup and expected exit/event checks](practice/README.md) — Includes the intentional unavailable-mode failure and a verifier negative test.

## Check your understanding

The selected events now have a consistent, readable log structure.

## Next lesson

Next, connect useful log events to the request trace.

## Python source files

These copies remove the download wrapper from the supplied Python source. These two files were also exercised locally in all three teaching modes; downstream collector and trace behavior were not tested. Read the resource instructions before running anything.

- [verify_logs.py](practice/verify_logs.py)
- [structured_logs.py](practice/structured_logs.py)
