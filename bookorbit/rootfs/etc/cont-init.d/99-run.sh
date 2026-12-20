#!/usr/bin/env bashio
# shellcheck shell=bash
set -e

bashio::log.info "Configuring BookOrbit..."

# ---------------------------------------------------------------------------
# Required options
# ---------------------------------------------------------------------------
DB_HOST="$(bashio::config 'db_host')"
if [ -z "${DB_HOST}" ] || [ "${DB_HOST}" = "null" ]; then
    bashio::exit.nok "db_host is required: BookOrbit stores its library in an external PostgreSQL database with pgvector (e.g. core-postgres from a PostgreSQL community add-on)."
fi

APP_URL="$(bashio::config 'app_url')"
if [ -z "${APP_URL}" ] || [ "${APP_URL}" = "null" ]; then
    bashio::exit.nok "app_url is required: the public URL used by emails, Kobo endpoints and OIDC (e.g. http://192.168.1.1:3000)."
fi

DB_PASSWORD="$(bashio::config 'db_password')"
if [ -z "${DB_PASSWORD}" ] || [ "${DB_PASSWORD}" = "null" ]; then
    bashio::exit.nok "db_password is required: password of the PostgreSQL user for the BookOrbit database."
fi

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

ensure_secret() {
    local secret_name="$1"
    local min_length="${2:-16}"
    local option_name="$3"
    local secret_file="/data/secrets/${secret_name}"
    local secret_value=""

    if bashio::config.has_value "${option_name}"; then
        secret_value="$(bashio::config "${option_name}")"
        bashio::log.info "Using configured ${option_name}"
    elif [ -f "${secret_file}" ]; then
        secret_value="$(cat "${secret_file}")"
        bashio::log.info "Using persisted ${secret_name}"
    else
        secret_value="$(openssl rand -hex 32)"
        printf '%s' "${secret_value}" > "${secret_file}"
        chmod 600 "${secret_file}"
        bashio::log.warning "Generated a fresh ${secret_name}; it persists in /data/secrets. Set ${option_name} explicitly if you need a stable value."
    fi

    if [ "${#secret_value}" -lt "${min_length}" ]; then
        bashio::exit.nok "${secret_name} must be at least ${min_length} characters (current: ${#secret_value})."
    fi
    export "${secret_name}=${secret_value}"
}

ensure_secret "JWT_SECRET" 16 "jwt_secret"
ensure_secret "SETUP_BOOTSTRAP_TOKEN" 16 "setup_bootstrap_token"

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

if bashio::config.has_value 'TZ'; then
    TZ_VAL="$(bashio::config 'TZ')"
    export TZ="${TZ_VAL}"
    bashio::log.info "Timezone set to ${TZ}"
fi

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

if bashio::config.has_value 'env_vars'; then
    bashio::log.info "Setting custom environment variables"
    while IFS=$'\t' read -r VAR_NAME VAR_VALUE; do
        [ -z "${VAR_NAME}" ] && continue
        export "${VAR_NAME}=${VAR_VALUE}"
        bashio::log.info "Set env var: ${VAR_NAME}"
    done < <(jq -r '(.env_vars // []) | .[] | [(.name // ""), (.value // "")] | @tsv' /data/options.json)
fi

bashio::log.info "Starting BookOrbit on port ${PORT} (database ${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_DB})..."

# Foreground supervision: the upstream entrypoint runs migrations and then the
# server (via tini), using paths relative to /app. Exec it from /app so HA owns
# the process lifetime.
cd /app || exit 1
exec /sbin/tini -s -- sh /app/entrypoint.sh
