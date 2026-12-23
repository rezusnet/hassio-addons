#!/usr/bin/with-contenv bashio
# shellcheck shell=bash disable=SC2034
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Starting RezusCloud add-on initialization"

export REZUSCLOUD_DATA_DIR="/data/rezuscloud"
export REZUSCLOUD_ADDR=":3000"
export REZUSCLOUD_MACHINELINK_ADDR=":50180"
export REZUSCLOUD_PROVIDER_ADDR=":50190"
export REZUSCLOUD_MODE="standalone"

if bashio::config.has_value 'join_token'; then
    REZUSCLOUD_JOIN_TOKEN="$(bashio::config 'join_token')"
    export REZUSCLOUD_JOIN_TOKEN
    bashio::log.info "Join token configured"
fi

if bashio::config.true 'backup_enabled'; then
    export REZUSCLOUD_BACKUP_ENABLED="true"
    if bashio::config.has_value 'backup_s3_endpoint'; then
        REZUSCLOUD_BACKUP_S3_ENDPOINT="$(bashio::config 'backup_s3_endpoint')"
        export REZUSCLOUD_BACKUP_S3_ENDPOINT
    fi
    if bashio::config.has_value 'backup_s3_bucket'; then
        REZUSCLOUD_BACKUP_S3_BUCKET="$(bashio::config 'backup_s3_bucket')"
        export REZUSCLOUD_BACKUP_S3_BUCKET
    fi
    bashio::log.info "Backup enabled"
fi

mkdir -p "${REZUSCLOUD_DATA_DIR}"

bashio::log.info "RezusCloud initialization complete"
