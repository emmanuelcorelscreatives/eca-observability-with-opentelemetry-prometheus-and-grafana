# Run and check the structured-log exercise

Use Python 3.10+ and the standard library only. Run these commands in a disposable copy of this folder; the redirections replace files with the same names. The original resource downloads include prose wrappers, so run the clean Python copies here.

```sh
python3 structured_logs.py normal > normal.jsonl
python3 structured_logs.py slow > slow.jsonl
python3 structured_logs.py unavailable > failed.jsonl
```

Run those commands separately. Expected exits are **0, 0, and 1**, respectively. The third is an intentional simulated checkout failure, not a setup failure or a reason to ignore every error. If your shell stops after failures, run the verifier in a separate command after confirming all three files exist and the expected exits were observed.

```sh
python3 verify_logs.py normal.jsonl slow.jsonl failed.jsonl
```

Expect three checked records per file. All modes start with INFO `checkout.started`. Normal has INFO `inventory.lookup_completed`, then INFO `checkout.completed`; slow has WARNING `inventory.lookup_slow`, then INFO `checkout.completed`; unavailable has ERROR `inventory.lookup_failed`, then ERROR `checkout.failed`. The start duration is JSON `null`. Later durations are nonnegative finite numbers, not booleans. Timing values vary; the slow mode deliberately sleeps, so the exact duration is not a pass criterion.

The corrected verifier fails on malformed JSON, duplicate keys, missing or extra fields, incorrect order/severity/outcome, invalid or decreasing UTC timestamps, and invalid durations even under `python3 -O`. In a **copy** of `slow.jsonl`, change the lookup severity to INFO and verify that the checker exits nonzero. A valid timestamp format and record order do not prove clocks were synchronized; an actual clock adjustment can require investigation rather than editing logs to pass.

This exercise generates real output from the local teaching program, with **synthetic checkout conditions**. It does not call an inventory service, connect to a collector, correlate traces, prove production log delivery or benchmark latency. The records are emitted by `checkout-api`; `inventory.*` is the event name inside that program, not evidence that a separate inventory service logged the event.
