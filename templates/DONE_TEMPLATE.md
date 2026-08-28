# DONE — {TASK_NAME}

Invalid without all three: **commit SHA**, **verify command + exit 0**, **what was checked**.
A file named `*-DONE.md` with only prose is not done.

## Claim
- **Task**: {one line}
- **Date**: {YYYY-MM-DD}
- **Commit**: `{full_or_short_sha}` — `{subject}`
- **Branch**: `{branch}`
- **Deployed?** no | yes → host `{host}` SHA on server `{prod_sha}`

## Verify (required)
| Check | Command | Result |
|---|---|---|
| Tests | `{pnpm test / pytest / vitest}` | exit {n}, {summary} |
| Live / API | `{curl -sS ...}` | HTTP {code}, {key field} |
| Code | `{path}:{line}` | {what the line proves} |

## Not enough
- "works on my machine"
- checkbox in STATE.md
- agent saying DONE
