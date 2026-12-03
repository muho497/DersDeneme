---
description: Sunday review — fill the scorecard, answer the five questions, delete one step
---
Use the **mirror** subagent, then the **simplifier** subagent.

1. Mirror: add this week's row to `data/scorecard.csv` (week ending date, meetings_held, target=3, new_pilots, revenue_try, note). Lead with what did not happen.
2. Mirror: answer the five Sunday questions in `docs/03-decisions-log.md` under today's date.
3. Mirror: list any root tip in `data/roots.json` unmoved for 2+ weeks → write "plan changes" with one concrete change (offer, channel, customer, product — in that order).
4. Simplifier: delete or merge one step; write before → after.
5. Update `docs/00-state.md` if any number or level changed.
6. Rewrite `memory/context.md` (max 60 lines; newest truth wins; keep "Muhammet decided" and "Claude proposed" separate).
7. Append to `memory/journal/<today>.md`, run `python3 scripts/check_all.py`, then commit and push. One change per commit.
8. End with: this week's number, the one move for Monday morning, and one question for Muhammet if a decision is his.
