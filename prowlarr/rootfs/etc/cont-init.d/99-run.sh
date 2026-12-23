#!/usr/bin/env bashio
# shellcheck source=/dev/null
. /usr/local/lib/ha_common.sh
set -e

bashio::log.info "Starting Prowlarr add-on initialization"

LOCATION="$(bashio::config 'data_location')"

ha::apply_tz

mkdir -p "${LOCATION}/data"

bashio::log.info "Data location: ${LOCATION}"

bashio::log.info "Prowlarr initialization complete"
