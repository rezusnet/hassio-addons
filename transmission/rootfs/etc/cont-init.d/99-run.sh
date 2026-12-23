#!/usr/bin/env bashio
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Starting Transmission add-on initialization"

LOCATION="$(bashio::config 'data_location')"

ha::apply_tz

mkdir -p "${LOCATION}/data" \
    "${LOCATION}/downloads" \
    "${LOCATION}/watch"

bashio::log.info "Data location: ${LOCATION}"

bashio::log.info "Transmission initialization complete"
