#!/usr/bin/env python3
"""Block banned public claims. Usage: check_claims.py [files...]
With no files: builds the website to a temp file and checks it, the offer page and drafts/."""
import json, re, subprocess, sys, tempfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
pats = [(re.compile(p), why) for p, why in json.loads((ROOT / 'data/banned_claims.json').read_text())['patterns']]
files = [pathlib.Path(f) for f in sys.argv[1:]]
if not files and not (ROOT / 'site/patch.py').exists():
    files = sorted((ROOT / 'drafts').rglob('*.md')) + sorted((ROOT / 'drafts').rglob('*.txt'))
elif not files:
    out = pathlib.Path(tempfile.gettempdir()) / 'nx_site_check.html'
    r = subprocess.run([sys.executable, str(ROOT / 'site/patch.py'), str(ROOT / 'site/source/index.html'), str(out)], capture_output=True, text=True)
    if r.returncode:
        print('BUILD FAILED\n' + r.stdout[-800:] + r.stderr[-800:]); sys.exit(1)
    files = [out, ROOT / 'site/out/teklif.html'] + sorted((ROOT / 'drafts').rglob('*.md')) + sorted((ROOT / 'drafts').rglob('*.txt'))
bad = 0
for f in files:
    t = f.read_text(encoding='utf-8', errors='ignore')
    for rx, why in pats:
        for m in rx.finditer(t):
            bad += 1
            ctx = t[max(0, m.start() - 60):m.end() + 60].replace('\n', ' ')
            print(f'BLOCKED {f.name}: "{m.group(0)}" — {why}\n   …{ctx}…')
print(f'claims check: {"FAIL" if bad else "PASS"} · {len(files)} files · {bad} hits')
sys.exit(1 if bad else 0)
