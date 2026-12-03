# Office memory

Every Claude Code session, including the scheduled runs, starts with no memory. This folder is the memory, and it persists because it is committed to git.

| File | What it holds | Who writes it | Rule |
|---|---|---|---|
| `context.md` | One page: what matters right now | Sunday run rewrites it | ≤ 60 lines; newest truth wins |
| `journal/YYYY-MM-DD.md` | What each run did, found and decided | Every session appends | Append only; one file a day |
| `lessons.md` | Failure → fix → where it is enforced | auditor | Append only |
| `../data/trust.json` | How much each tool may do alone | auditor, after evidence | One step up at a time |

**Start of every session.** Read `docs/00-state.md`, `memory/context.md` and the last 7 files in `journal/`.

**End of every session.** Append to today's journal with:
- what was done (with evidence paths);
- what failed;
- open decisions for Muhammet;
- the next action.

Then commit, one change per commit, and push to `main`. The guard hook runs the checks before any push.

**Never in memory:** health information about anyone, ID or bank numbers, or passwords. Students' data stays in the centres' systems, never here.
