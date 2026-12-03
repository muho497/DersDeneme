---
name: claims-check
description: Use before any text goes public (website, offer page, applications, posts, messages) — checks it against the claims ledger and the banned-claims list.
---
# Claims check

1. Run `python3 scripts/check_claims.py [files…]`. With no arguments it builds the website and checks the built pages, the offer page and `drafts/`.
2. Any hit on the banned list blocks publishing. Fix the text; never edit the list to make a check pass.
3. For a new claim that is not in `docs/02-claims-ledger.md`, add it under "Unverified" and ask Muhammet. Do not publish it until he confirms.
