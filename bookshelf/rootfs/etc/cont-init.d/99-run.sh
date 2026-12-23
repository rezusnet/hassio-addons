#!/usr/bin/env bashio
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Starting Bookshelf add-on initialization"

LOCATION="$(bashio::config 'data_location')"

ha::apply_tz

if bashio::config.has_value 'metadata_url'; then
    METADATA_URL="$(bashio::config 'metadata_url')"
    export METADATA_URL
    bashio::log.info "Metadata source: ${METADATA_URL}"
else
    bashio::log.info "Using default metadata source (api.bookinfo.pro)"
fi

mkdir -p "${LOCATION}/data"

bashio::log.info "Data location: ${LOCATION}"

bashio::log.info "Bookshelf initialization complete"
