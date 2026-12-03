---
name: verify-before-done
description: Use before reporting any task as done. Requires evidence for every claim of completion — a file path, a screenshot, a command output, a link — and runs the checks.
---
# Verify before done

Done means verified. "I wrote it" is not evidence.

1. List what you claim to have done, one line each.
2. Attach the evidence for each line:
   - **File written:** its path and a one-line excerpt.
   - **Page or site built:** run `python3 scripts/check_all.py`, then a Playwright screenshot path (390 px and 1440 px).
   - **Number stated:** its source file and row.
   - **Message drafted:** run `python3 scripts/eval_message.py <file>`, which checks word count, one ask, and no banned claims.
3. If a line has no evidence, it is not done. Say so plainly.
4. Lead your report with what failed or is unverified, then what passed.
