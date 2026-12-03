#!/usr/bin/env python3
"""Evals are unit tests for agents. Each case in evals/cases/*.json names a checker and an
input file; 'expect' is pass or fail. A case that a checker grades wrongly fails the suite.
Agent outputs saved under evals/out/ are graded the same way (expect: pass)."""
import json, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
cases = sorted((ROOT / 'evals/cases').glob('*.json')); bad = 0
for c in cases:
    d = json.loads(c.read_text())
    r = subprocess.run([sys.executable, str(ROOT / 'scripts' / d['checker']), str(ROOT / d['input'])], capture_output=True, text=True)
    got = 'pass' if r.returncode == 0 else 'fail'
    if got != d['expect']:
        bad += 1; print(f'WRONG {c.stem}: expected {d["expect"]}, got {got} · {r.stdout.strip()}')
print(f'evals: {len(cases) - bad}/{len(cases)} graded correctly')
sys.exit(1 if bad else 0)
