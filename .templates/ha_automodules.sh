#!/bin/sh
# shellcheck disable=SC2015
set -e

MODULES="$1"
# The option/env export lives in ha_common.sh (sourced by ha_entrypoint.sh).
MODULES="$MODULES 00-banner.sh 01-custom_script.sh 01-config_yaml.sh"
echo "To download : $MODULES"

if ! command -v bash > /dev/null 2> /dev/null; then
    (apt-get update && apt-get install -yqq --no-install-recommends bash || apk add --no-cache bash) > /dev/null
fi

if ! command -v curl > /dev/null 2> /dev/null; then
    (apt-get update && apt-get install -yqq --no-install-recommends curl || apk add --no-cache curl) > /dev/null
fi

(apt-get update && apt-get install -yqq --no-install-recommends ca-certificates || apk add --no-cache ca-certificates) > /dev/null 2>&1 || true

mkdir -p /etc/cont-init.d

for scripts in $MODULES; do
    echo "$scripts"
    success=false
    for attempt in 1 2 3 4 5; do
        if curl -f -L -s -S "https://raw.githubusercontent.com/rezusnet/hassio-addons/master/.templates/$scripts" -o /etc/cont-init.d/"$scripts" \
            && [ "$(sed -n '/\/bin/p;q' /etc/cont-init.d/"$scripts")" != "" ]; then
            success=true
            break
        fi
        echo "Attempt $attempt failed for $scripts, retrying in ${attempt}s..."
        sleep "$attempt"
    done
    if [ "$success" != "true" ]; then
        echo "script failed to install $scripts after 5 attempts"
        exit 1
    fi
done

chmod -R 755 /etc/cont-init.d
