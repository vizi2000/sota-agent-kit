# Agent constitution (kit)

Lean context. Surgical diffs. Verify, then report. No secrets in git.

## 1. Communication

- Polish with the human. English in code, commits, comments.
- Lead with the answer. Work in <30 min chunks.
- Ask only for architecture forks or destructive ops.

## 2. Code

- Human-readable. No spare abstractions.
- Specs-first for non-trivial work. Plan, then change only needed files.
- Soft caps: ~300 lines/file, ~50 lines/function.
- Changelog before commit. SemVer.

## 3. Sources of truth

| Topic | Source |
|---|---|
| Progress | `.planning/STATE.md` |
| Done | `*-DONE.md` **only** with SHA + verify exit 0 + evidence |
| Decisions | `docs/diary/YYYY-MM-DD_topic.md` |
| Deploy how-to | `PROJECT_MANIFEST.md` (names and paths, never secret values) |
| Fleet map | private `DEPLOYMENT_REGISTRY.md` — **not** this public kit |
| Releases | `CHANGELOG.md` |

Do not create `PROGRESS.md` next to `STATE.md`.
Do not trust `status/*-DONE.md` that lacks a SHA.

## 4. DONE contract

A `*-DONE.md` is invalid unless it contains:

1. Git commit SHA
2. A verification command and its exit code / output
3. What was checked (`path:line` or HTTP/JSON field)

Template: `templates/DONE_TEMPLATE.md`

## 5. Security

- `.env.example` with placeholders only.
- Production: never `git checkout -- .` or `git clean -fd`; use `git stash`.
- Backup env and DB before risky ops.

## 6. Context

- Heavy logs and reports go to `/tmp/<name>.md`.
- Chat: 2–3 line status + path.
- Durable notes: vault / mem-agent, not the prompt window.
