ARG BUILD_FROM
ARG BUILD_VERSION
FROM ${BUILD_FROM} AS openbao-source

FROM alpine:3

ARG BUILD_ARCH
ARG BUILD_VERSION

USER root

RUN apk add --no-cache \
        bash \
        ca-certificates \
        curl \
        jq \
        su-exec

# Dedicated non-root user for the vault process itself; the cont-init
# supervisor runs as root (HAOS add-on convention) and drops privileges
# via su-exec before starting `bao server`.
RUN addgroup -S openbao && adduser -S -G openbao openbao

COPY --from=openbao-source /usr/bin/bao /usr/local/bin/bao

COPY rootfs/ /
RUN find . -type f \( -name "*.sh" -o -name "run" -o -name "finish" \) -print -exec chmod +x {} \;

ARG MODULES="00-banner.sh 01-custom_script.sh"

COPY --from=templates ha_automodules.sh /ha_automodules.sh
RUN chmod 744 /ha_automodules.sh && /ha_automodules.sh "$MODULES" && rm /ha_automodules.sh

ENV PACKAGES=""

COPY --from=templates ha_autoapps.sh /ha_autoapps.sh
RUN chmod 744 /ha_autoapps.sh && /ha_autoapps.sh "$PACKAGES" && rm /ha_autoapps.sh

COPY --from=templates ha_entrypoint.sh /ha_entrypoint.sh
RUN chmod 755 /ha_entrypoint.sh

COPY --from=templates bashio-standalone.sh /usr/local/lib/bashio-standalone.sh
RUN chmod 0755 /usr/local/lib/bashio-standalone.sh
COPY --from=templates ha_common.sh /usr/local/lib/ha_common.sh
RUN chmod 0755 /usr/local/lib/ha_common.sh

VOLUME ["/data"]
WORKDIR /

ENTRYPOINT ["/usr/bin/env"]
CMD ["/ha_entrypoint.sh"]

ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_DESCRIPTION
ARG BUILD_NAME
ARG BUILD_REF
ARG BUILD_REPOSITORY
ARG BUILD_VERSION
ENV BUILD_VERSION="${BUILD_VERSION}"
LABEL \
    io.hass.name="${BUILD_NAME}" \
    io.hass.description="${BUILD_DESCRIPTION}" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="rezusnet (https://github.com/rezusnet)" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="Home Assistant Add-ons" \
    org.opencontainers.image.authors="rezusnet (https://github.com/rezusnet)" \
    org.opencontainers.image.licenses="MPL-2.0" \
    org.opencontainers.image.url="https://openbao.org" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/master/openbao/DOCS.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version="${BUILD_VERSION}"

# sys/seal-status answers 200 whether sealed or not — a good liveness probe.
# The https attempt with -k covers the ssl option; plain http is the default.
HEALTHCHECK \
    --interval=30s \
    --retries=5 \
    --start-period=10s \
    --timeout=5s \
    CMD curl -sfk https://localhost:8200/v1/sys/seal-status \
        || curl -sf http://localhost:8200/v1/sys/seal-status \
        || exit 1
