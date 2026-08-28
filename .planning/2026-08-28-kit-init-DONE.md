# DONE — initial kit publish

Invalid without all three: **commit SHA**, **verify command + exit 0**, **what was checked**.

## Claim
- **Task**: Publish sota-agent-kit v0.1.0
- **Date**: 2026-08-28
- **Commit**: `831ad5f0c40252417cd7f7266a793c72ac3a49da` — `chore(kit): initial SOTA agent operating kit`
- **Branch**: `main`
- **Deployed?** no

## Verify (required)
| Check | Command | Result |
|---|---|---|
| Kit files | `python3 scripts/check_kit.py` | exit 0, PASS 16 files, CHANGELOG 0.1.0 |
| DONE gate | `python3 scripts/check_done.py templates/DONE_TEMPLATE.md` | exit 1 (placeholder has no SHA — expected) |
| Code | `scripts/check_done.py:10` | SHA regex requires 7-40 hex |

## Not enough
- "works on my machine"
- checkbox in STATE.md
- agent saying DONE
