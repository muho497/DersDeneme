#!/usr/bin/env python3
"""Check one outreach message (a follow-up or first contact). Usage: eval_message.py <file> [--lang tr|en]
Rules: under 90 words · exactly one ask (one question mark, or one line starting 'ASK:') · no banned claims · no begging words."""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
f = pathlib.Path(sys.argv[1]); t = f.read_text(encoding='utf-8')
body = re.sub(r'^(subject|konu)\s*:.*$', '', t, flags=re.I | re.M).strip()
words = len(re.findall(r'\w+', body)); asks = body.count('?') + len(re.findall(r'^ASK:', body, re.M))
pats = [(re.compile(p), w) for p, w in json.loads((ROOT / 'data/banned_claims.json').read_text())['patterns']]
needy = re.findall(r'\b(please please|lütfen lütfen|desperate|çaresiz|any help|ne olur)\b', body, re.I)
fails = []
if words > 90: fails.append(f'{words} words (max 90)')
if asks != 1: fails.append(f'{asks} asks (need exactly 1)')
fails += [f'banned claim: {w}' for rx, w in pats if rx.search(body)]
if needy: fails.append('needy wording: ' + ', '.join(needy))
print(('FAIL · ' + ' · '.join(fails)) if fails else f'PASS · {words} words · 1 ask')
sys.exit(1 if fails else 0)
