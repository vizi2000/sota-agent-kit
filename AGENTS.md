<!-- CONTEXT & MEMORY PROTOCOL -->
<!-- Global rules: rules/CONSTITUTION.md -->
<!-- Dumps: /tmp/<name>.md — chat stays 2-3 lines + path -->

# AGENTS.md — sota-agent-kit

This repository is the **agent operating kit**, not a product app.

## Before coding

1. Read `rules/CONSTITUTION.md`.
2. Read `.planning/STATE.md`.
3. Do not create `PROGRESS.md`.
4. Do not write `*-DONE.md` without commit SHA + verify command + evidence.

## Verify

```bash
python3 scripts/check_kit.py
python3 scripts/check_done.py <path-to-DONE.md>
```

## Git

- English commits: `type(scope): summary`
- Trailer (this author's projects):
  `Developed by Wojciech Wiesner wojciech@theones.io -= join.theones.io =- be The One Who Is Many -`
- Never commit `.env`, keys, tokens, or raw passwords.

## Language

Polish with the owner. English in code, commits, and comments.
