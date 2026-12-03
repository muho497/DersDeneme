---
description: Rebuild the website from site/patch.py, check it, and publish to GitHub Pages (asks before pushing)
---
Follow `site/BUILD.md`:
1. Build: `python3 site/patch.py site/source/index.html site/out/index.html`.
2. Check every public claim you changed against `docs/02-claims-ledger.md`. Refuse to publish an unverified claim.
3. Browser-check with Playwright: no page errors; EN, TR and AR render; mobile width 390 has no horizontal scroll.
4. Copy `site/out/index.html` and `site/out/teklif.html` into the clone of `muho497/muho497.github.io`, and commit with a one-line summary of what changed. Muhammet gave standing permission in Dec 2026 to publish the website after changes, so push. The guard hook runs every check first and blocks banned claims. Scheduled runs never publish the site.
5. After pushing, confirm the Pages deploy succeeded (`gh run list -R muho497/muho497.github.io -L 1`).
