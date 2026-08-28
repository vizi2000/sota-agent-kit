# PROJECT MANIFEST — {PROJECT_NAME}

Local infra index. Update when deploy path, port, or env *names* change.

**Never store raw passwords, tokens, or private keys in this file.**

## 1. Deployment

| Field | Value |
|---|---|
| Environment | `{prod / staging}` |
| Host | `{ssh-alias}` |
| Path | `{/opt/app}` |
| Process | `{pm2 name / systemd unit / docker compose}` |
| Public URL | `https://{domain}` |
| Local bind | `127.0.0.1:{PORT}` |

## 2. Env names (locations only)

| Variable | Lives at | Purpose |
|---|---|---|
| `DATABASE_URL` | `{path-to-env-file}` | Postgres |
| `FEEDBY_API_KEY` | `{path-to-env-file}` | Feedback ingest |

## 3. Dependencies

- Database: `{engine}` on `{host-label}`
- Feedback: Feedby (optional)
- Other: `{list}`
