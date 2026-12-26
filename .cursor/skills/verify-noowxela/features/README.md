# noowxela verification map

This directory is the maintained source for verifying the user-facing behaviour of `noowxela`. Read this index first, then open the feature file for the behaviour you are proving.

## Baseline preconditions

- `$V launch --evidence /tmp/verify-noowxela-evidence`, then `$V doctor`.

## Proof and skip reporting

- Capture the user action and the resulting state, not only the final screen.
- Name artifacts with the feature id, e.g. `<feature>-01-before.png`, `<feature>-02-after.png`.
- Report an unreachable path with the attempted command and the unmet precondition. Do not report a skipped entry point as verified through a different path.
- Never weaken a journey to make it pass; record the failure and the reason in that feature's `Gotchas`.

## Features

- [Profile project cards](./profile-cards.md) — cards, dividers and links on the profile README
