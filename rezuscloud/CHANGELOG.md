<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 0.0.1.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 0.0.1.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 0.0.1 (2026-05-31)

- Initial release based on RezusCloud v0.0.1-22
- Non-LSIO add-on with multi-stage build from upstream GHCR image
- WebUI via HA ingress sidebar on port 3000
- MachineLink gRPC on port 50180
- Provider gRPC on port 50190
- SQLite state stored in /data/rezuscloud
- Configurable join token, ingress type, and S3 backup
- Host network + Docker API for Talos container management
- Watchdog via /healthz endpoint
