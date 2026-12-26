# noowxela agent notes

GitHub profile README repo.

## Verification and guardrails

Before claiming a change is done, prove it with `.cursor/skills/verify-noowxela/SKILL.md` (evidence in `/tmp/verify-noowxela-evidence/`).

| Rule | Enforced by |
| --- | --- |
| Every relative image/link in the profile README resolves to a tracked file (case-sensitive) | `python3 scripts/check-profile.py`, run in CI |
