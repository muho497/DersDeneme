#!/usr/bin/env python3
"""Every hard check the office has. Run before saying 'done' and before any push."""
import subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
steps = [
    ('claims', [sys.executable, 'scripts/check_claims.py']),
    ('variables', [sys.executable, 'data/build_variables.py']),
    ('evals', [sys.executable, 'scripts/eval_run.py']),
]
ok = True
for name, cmd in steps:
    if not (ROOT / cmd[1]).exists():
        print(f'SKIP {name}: {cmd[1]} not in this repo'); continue
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    last = (r.stdout.strip().splitlines() or [''])[-1]
    print(f'{"PASS" if r.returncode == 0 else "FAIL"} {name}: {last}')
    if r.returncode:
        ok = False; print(r.stdout[-1200:], r.stderr[-600:])
sys.exit(0 if ok else 1)
