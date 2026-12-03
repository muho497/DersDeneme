#!/usr/bin/env python3
"""PreToolUse hook for Bash (layered enforcement: rules held by tooling, not by memory).
- Any `git push` runs every check first; a failure blocks the push.
- Force pushes and deleting memory/ or docs/ are blocked outright.
Exit code 2 blocks the tool call and shows the reason to Claude."""
import json, re, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
cmd = (data.get('tool_input') or {}).get('command', '') or ''
def block(msg):
    print(msg, file=sys.stderr); sys.exit(2)
if re.search(r'git\b[^;&|]*\bpush\b[^;&|]*(--force\b|\s-f\b)', cmd):
    block('Blocked: force-push rewrites shared history. Ask Muhammet first.')
if re.search(r'rm\s+-[a-z]*r[a-z]*f?\s+[^;&|]*\b(memory|docs)\b', cmd):
    block('Blocked: memory/ and docs/ are the office memory and records; they are never deleted. Archive instead.')
if re.search(r'\bgit\b[^;&|]*\bpush\b', cmd):
    r = subprocess.run([sys.executable, str(ROOT / 'scripts/check_all.py')], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        block('Blocked: checks failed before push.\n' + r.stdout[-1500:])
    if 'muho497.github.io' in cmd or 'muho497.github.io' in (data.get('cwd') or ''):
        site = ROOT.parent / 'muho497.github.io' / 'index.html'
        if site.exists():
            r2 = subprocess.run([sys.executable, str(ROOT / 'scripts/check_claims.py'), str(site), str(site.parent / 'teklif.html')], capture_output=True, text=True)
            if r2.returncode:
                block('Blocked: the live-site files contain banned claims.\n' + r2.stdout[-1500:])
sys.exit(0)
