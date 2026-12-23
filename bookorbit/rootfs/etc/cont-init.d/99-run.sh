#!/usr/bin/env bashio
# shellcheck shell=bash
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Configuring BookOrbit..."

# ---------------------------------------------------------------------------
# Required options
# ---------------------------------------------------------------------------
ha::require db_host "db_host is required: BookOrbit stores its library in an external PostgreSQL database with pgvector (e.g. core-postgres from a PostgreSQL community add-on)."
ha::require app_url "app_url is required: the public URL used by emails, Kobo endpoints and OIDC (e.g. http://192.168.1.1:3000)."
ha::require db_password "db_password is required: password of the PostgreSQL user for the BookOrbit database."

DB_HOST="$(bashio::config 'db_host')"
APP_URL="$(bashio::config 'app_url')"
DB_PASSWORD="$(bashio::config 'db_password')"

# ---------------------------------------------------------------------------
# Database connection (bookorbit's entrypoint builds DATABASE_URL from these)
# ---------------------------------------------------------------------------
export POSTGRES_HOST="${DB_HOST}"
POSTGRES_PORT="$(bashio::config 'db_port')"
POSTGRES_USER="$(bashio::config 'db_user')"
POSTGRES_PASSWORD="${DB_PASSWORD}"
POSTGRES_DB="$(bashio::config 'db_name')"
export POSTGRES_PORT POSTGRES_USER POSTGRES_PASSWORD POSTGRES_DB

# ---------------------------------------------------------------------------
# Secrets: config value > persisted value > generated
# (same pattern as the mastodon add-on; kept under /data/secrets)
# ---------------------------------------------------------------------------
mkdir -p /data/secrets /data/covers /data/book-bucket

ha::secret JWT_SECRET jwt_secret --length 32 --min 16 --file /data/secrets/JWT_SECRET
ha::secret SETUP_BOOTSTRAP_TOKEN setup_bootstrap_token --length 32 --min 16 --file /data/secrets/SETUP_BOOTSTRAP_TOKEN

# On first run SETUP_BOOTSTRAP_TOKEN seeds the app's setup wizard: open the
# web UI and complete setup (the token is sent as the x-setup-token header).
# If it was auto-generated above, copy the generated value from the log.
bashio::log.info "First run: open the BookOrbit web UI at ${APP_URL} and complete setup using SETUP_BOOTSTRAP_TOKEN."

# ---------------------------------------------------------------------------
# Application environment
# ---------------------------------------------------------------------------
export APP_URL
export NODE_ENV="production"
export PORT="3000"
export HOST="0.0.0.0"
export APP_DATA_PATH="/data"
export HOME="${HOME:-/tmp}"

PUID_VAL="$(bashio::config 'PUID')"
PGID_VAL="$(bashio::config 'PGID')"
case "${PUID_VAL}" in
    '' | 0 | null) PUID_VAL=1000 ;;
esac
case "${PGID_VAL}" in
    '' | 0 | null) PGID_VAL=1000 ;;
esac
export PUID="${PUID_VAL}"
export PGID="${PGID_VAL}"

HEAP="$(bashio::config 'node_max_old_space_size')"
export NODE_MAX_OLD_SPACE_SIZE="${HEAP}"

ha::apply_tz

if bashio::config.has_value 'trust_proxy'; then
    TRUST_PROXY="$(bashio::config 'trust_proxy')"
    export TRUST_PROXY
    bashio::log.info "TRUST_PROXY set to ${TRUST_PROXY}"
fi

if bashio::config.true 'disable_local_auth'; then
    export DISABLE_LOCAL_AUTH="true"
    bashio::log.info "Local auth disabled (SSO/OIDC only)"
fi

# Library folder on the media share; exposed inside the container as /books
# (the path to type into the app's library settings), replacing the empty
# /books directory baked into the upstream image.
BOOKS_PATH="$(bashio::config 'books_path')"
mkdir -p "${BOOKS_PATH}"
rm -rf /books
ln -sfn "${BOOKS_PATH}" /books
bashio::log.info "Books folder: ${BOOKS_PATH} (visible to the app as /books)"

ha::env_vars

bashio::log.info "Starting BookOrbit on port ${PORT} (database ${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_DB})..."

# Foreground supervision: the upstream entrypoint runs migrations and then the
# server (via tini), using paths relative to /app. Exec it from /app so HA owns
# the process lifetime.
cd /app || exit 1
exec /sbin/tini -s -- sh /app/entrypoint.sh
