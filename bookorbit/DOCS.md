# BookOrbit — Full Documentation

Full documentation is maintained in the [wiki](https://github.com/rezusnet/hassio-addons/wiki); this page is the in-repo operational reference for the add-on.

## Prerequisites

BookOrbit stores everything in an external **PostgreSQL database with pgvector** (search uses a `vector(256)` column and pgvector/hnsw indexes from the very first migration; the app creates the `vector` extension itself, but the database server must have the extension installed — plain stock Postgres images without pgvector will fail).

Recommended: a PostgreSQL community add-on (e.g. one exposing `core-postgres`), otherwise an external server. Create role and database once:

```sql
CREATE USER bookorbit WITH PASSWORD 'your_password';
CREATE DATABASE bookorbit OWNER bookorbit;
```

## First launch

1. Set `db_host`, `db_password` and `app_url` in the Configuration tab and start the add-on.
2. Open the **Web UI** at your `app_url` (default `http://<your-ha-ip>:3000`) and complete the **setup wizard** using `setup_bootstrap_token` (auto-generated on first start if empty — read it from the add-on log).
3. The wizard creates the first user. Add more users from the UI.
4. On the **Libraries** screen create a library pointing at the container path **`/books`** (see below) and run a scan.

## Library files

Book files live on the HAOS **media** share, mounted into the container read-write. The `books_path` option (default `/media/books`) is symlinked to `/books` inside the container — type `/books` (not the host path) into the app's library settings, and put files under `/media/books` via Samba, Filebrowser, or SSH.

The app can write to libraries (Write & Rename, cover embedding); for read-only collections enable the app's **Read-only library** setting instead of changing the mount.

Covers, the book dock, caches and generated files live under `/data` (add-on data volume, backed up).

## Configuration

All options are configured in the Home Assistant add-on **Configuration** tab.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `db_host` | string | _(required)_ | PostgreSQL hostname with pgvector (e.g. `core-postgres`). |
| `db_port` | port | `5432` | PostgreSQL port. |
| `db_user` | string | `bookorbit` | PostgreSQL role. |
| `db_name` | string | `bookorbit` | Database name. |
| `db_password` | password | _(required)_ | Role password. |
| `app_url` | string | _(required)_ | Public URL used by emails, Kobo endpoints, OIDC (e.g. `http://192.168.1.1:3000`). |
| `jwt_secret` | password | auto-generated | Token signing key (min 16 chars). Persisted under `/data/secrets`; set explicitly for stability. |
| `setup_bootstrap_token` | password | auto-generated | One-time setup-wizard token (sent as `x-setup-token`). |
| `books_path` | string | `/media/books` | Library folder on the media share; visible to the app as `/books`. |
| `TZ` | string | _(empty)_ | IANA timezone. |
| `node_max_old_space_size` | int | `1024` | Node heap MB; raise for very large libraries. |
| `trust_proxy` | string | _(empty)_ | `TRUST_PROXY` for reverse-proxy deployments (`true`/`yes`/proxy IP/CIDR). |
| `disable_local_auth` | bool | `false` | SSO/OIDC-only login. |
| `PUID` / `PGID` | int | `0` | File ownership for app-written files (`0` → container default 1000). |
| `env_vars` | list | `[]` | Extra environment variables (name/value pairs) for optional upstream settings (email keys, AI provider keys, read-aloud worker...). |

## Network

Port **3000** is fixed (`3000/tcp`). The UI is served from absolute paths, so it is opened directly at `app_url`; the sidebar **Open Web UI** card and ingress proxy are not used.

## Troubleshooting

- **"database ... does not support the vector extension"** — the PostgreSQL server must have pgvector installed (community PostgreSQL add-ons and `pgvector/pgvector:*` images do; stock images may not).
- **Setup wizard rejects the token** — copy `setup_bootstrap_token` from the log of the current start, or set it in the Configuration tab and restart.
- **Search/sort misbehaves after a DB server change** — see the upstream [PostgreSQL collation guide](https://github.com/bookorbit/bookorbit/blob/main/docs/POSTGRES_COLLATION.md).

## Upstream

- Application: <https://bookorbit.app> — source: <https://github.com/bookorbit/bookorbit>
- Upstream image: `ghcr.io/bookorbit/bookorbit` (amd64 + arm64)
- Upstream docs: <https://github.com/bookorbit/bookorbit#quick-start-docker>
