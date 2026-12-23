## 0.4.21.182 (2026-12-24)

Update to upstream Bookshelf **0.4.21.182** (image `softcover-v0.4.21.182`). Manually pinned: the upstream project publishes container tags only (no GitHub releases/git tags), so the paused updater cannot track it.

- [Upstream container tags](https://github.com/pennydreadful/bookshelf/pkgs/container/bookshelf)

## 0.4.20.129.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 0.4.20.129.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 0.4.20.129.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 0.4.20.129 (2026-05-31)

- Initial release based on Bookshelf softcover-v0.4.20.129
- Uses pennydreadful/bookshelf (Readarr fork with native rreading-glasses support)
- Configurable metadata URL for self-hosted rreading-glasses instances
- HA ingress via sidebar (ingress_stream)
- SMB/CIFS network share mounting
- Local disk mounting (USB, SATA, NVMe)
- Custom environment variables
- AppArmor profile for media server permissions
