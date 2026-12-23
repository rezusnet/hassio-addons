## 0.1.0.4 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 0.1.0.3 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 0.1.0.2 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 0.1.0.1 (2026-12-21)

- Fix startup crash when the `env_vars` option was set (or empty): the environment variable loop aborted the startup script before the server started.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 0.1.0 (2026-05-25)

- Initial release based on blampe/rreading-glasses `latest`
- GoodReads and Hardcover metadata source support
- Bundled PostgreSQL for zero-config setup
- External PostgreSQL option for advanced users
