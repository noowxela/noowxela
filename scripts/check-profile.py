#!/usr/bin/env python3
"""Checks for the profile README: every relative image/link resolves to a tracked file (case-sensitive)."""
import re, subprocess, sys
from pathlib import Path
tracked = set(subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout.split('\n'))
text = Path('README.md').read_text()
errors = []
refs = re.findall(r'(?:src|href)="([^"]+)"', text) + re.findall(r'\]\(([^)\s]+)\)', text)
local = [r for r in refs if not re.match(r'^(https?:|//|#|mailto:)', r)]
for r in local:
    t = r.split('#')[0].split('?')[0]
    if t not in tracked:
        errors.append(f'README.md: references {r} but {t} is not a tracked file')
if errors:
    print(f'check-profile: {len(errors)} problem(s)')
    for e in errors: print('  - ' + e)
    sys.exit(1)
print(f'check-profile: OK ({len(local)} local reference(s) resolve)')
