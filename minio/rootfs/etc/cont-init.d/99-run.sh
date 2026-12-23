#!/usr/bin/env bashio
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Starting MinIO add-on initialization"

ha::apply_tz

ACCESS_KEY="$(bashio::config 'access_key')"
SECRET_KEY="$(bashio::config 'secret_key')"
DATA_LOCATION="$(bashio::config 'data_location')"

export MINIO_ROOT_USER="${ACCESS_KEY}"
export MINIO_ROOT_PASSWORD="${SECRET_KEY}"

mkdir -p "${DATA_LOCATION}"

nginx -c /etc/nginx/nginx.conf &
bashio::log.info "nginx reverse proxy started on :9001 -> :9002"

bashio::log.info "Data location: ${DATA_LOCATION}"
bashio::log.info "MinIO initialization complete"

exec minio server "${DATA_LOCATION}" \
    --console-address ":9002" \
    --address ":9000"
