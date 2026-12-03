---
description: Run the agent evals; add a case when a new failure appears
argument-hint: [new failure to capture]
---
1. Run `python3 scripts/eval_run.py` and `python3 scripts/check_all.py`, and report the results.
2. If $ARGUMENTS describes a new failure, call the **auditor**. It adds a fixture to `evals/fixtures/` and a case to `evals/cases/`, then reruns until the suite grades the case correctly.
