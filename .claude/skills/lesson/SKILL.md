---
name: lesson
description: Use when a mistake happens or the same correction is given twice — turns it into an enforced rule (check, skill or hook) and an eval case, via the auditor agent.
---
# Turn a failure into a lesson

Call the **auditor** subagent with three things: what went wrong, where it happened, and what the correct behaviour is. The auditor picks the strongest fix, in this order: a check script, a skill, then a one-line rule. It logs the fix in `memory/lessons.md` and adds an eval case. Then report the fix in one line.
