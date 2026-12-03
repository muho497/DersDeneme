---
description: Move the root-map tips (site + data/roots.json) on evidence, then rebuild the site
argument-hint: [what happened this week]
---
Input: $ARGUMENTS

1. Read `data/roots.json`. For each tip, decide on evidence only: done (d), growing now (g), next (n). A tip moves to done only with proof (a signed page, a payment, a published paper, a shipped release).
2. If a root's growing tip is done, promote its next tip to growing and propose a new next tip (ask Muhammet to confirm the wording).
3. Update `data/roots.json`, then mirror the change in the `ROOTS` list of the v8.5 block in `site/patch.py` (English + Turkish at least; Arabic/Russian/Chinese if you can translate faithfully, otherwise ask).
4. Rebuild per `site/BUILD.md` and show the diff. Do not publish; offer `/ship-site`.
