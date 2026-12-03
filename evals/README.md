# Evals: unit tests for agents

Following Lauren Tan's practice: an eval is a unit test for an agent. It catches regressions when a prompt, skill or model changes.

- `cases/*.json`: one case each, with a checker, an input and the expected result (pass or fail).
- `fixtures/`: known-good and known-bad examples.
- `out/`: real agent outputs saved for grading. A new failure mode gets a fixture and a case, added by the **auditor** agent.
- Run them with `python3 scripts/eval_run.py`, or all checks with `python3 scripts/check_all.py`.
- Next step: an agent-graded rubric for judgement calls (meeting prep, Sunday report). Grade it with a different model from the one that wrote the output, and save the rubric in `cases/`.
