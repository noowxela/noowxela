---
name: verify-noowxela
description: Verify the noowxela GitHub profile README: local images and cards resolve, and the README renders with its project cards. Use after editing README.md or assets/.
---

# Verify noowxela

`noowxela` is Alex's GitHub profile repo: its `README.md` is shown on https://github.com/noowxela. It contains project cards (`assets/card-*.svg|gif`) wrapped in links, dividers (`assets/divider-*.svg`), and lists of frameworks and languages. GitHub renders it; there is no build.

All commands run from the repo root. The helper is `.cursor/skills/verify-noowxela/scripts/verify-doc.py`.

```bash
V=.cursor/skills/verify-noowxela/scripts/verify-doc.py
```

Read `features/README.md` first, then the feature file for the behaviour you are proving.

## Launch

```bash
$V launch --evidence /tmp/verify-noowxela-evidence
```

- No server. `launch` creates the evidence dir and records HEAD.

## Doctor

```bash
$V doctor
```

Read-only. Checks `launch` ran, `python3` exists, and `README.md` exists.

## Drive

```bash
$V check                           # python3 scripts/check-profile.py
$V render README.md profile        # renders README with local assets -> profile.html + profile.png
```

## Evidence

- Evidence goes to the `--evidence` directory (default `/tmp/verify-noowxela-evidence`), outside any scratch dir, so cleanup keeps it.
- Proof standard: exercise the real user path, capture the command, its stdout/stderr and exit code, and the resulting state.
- Save `check.txt` and `profile.png`; confirm every card image is visible (a broken image shows as an empty box or alt text).
- External links (project sites) are not fetched; only local assets are checked.

## Cleanup

```bash
$V cleanup
```

Removes scratch state and the state file; evidence is kept.

## Helpers

- `.cursor/skills/verify-noowxela/scripts/verify-doc.py` — executable helper. Commands: `launch`, `doctor`, `check`, `render`, `run`, `evidence`, `cleanup`, `status`.
