<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 0.0.13 (2026-12-24)

Updated to upstream RezusCloud **0.0.13**:

### Changelog
* 98db3f8ee756542f293151a1b76e0f93a6634bdc feat(brand): adopt the RezusCloud mark (#219)

[Full release notes](https://github.com/rezuscloud/rezuscloud/releases/tag/v0.0.13)


## 0.0.1.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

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
