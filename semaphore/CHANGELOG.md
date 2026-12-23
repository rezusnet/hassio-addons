<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 2.20.26-r6 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 2.20.26-r5 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 2.20.26-r4 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 2.20.26-r3 (2026-12-21)

- Correct the AppArmor profile name to match the add-on slug.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 2.20.26-r2 (2026-12-16)

- Update to upstream v2.20.26
- Upstream release notes: https://github.com/semaphoreui/semaphore/releases


## 2.20.25-r2 (2026-12-15)

- Update to upstream v2.20.25
- Upstream release notes: https://github.com/semaphoreui/semaphore/releases


## 2.20.23-r2 (2026-11-10)

- Update to upstream v2.20.23
- Upstream release notes: https://github.com/semaphoreui/semaphore/releases


## 2.19.17-r2 (2026-10-20)

- Update to upstream v2.19.17
- Upstream release notes: https://github.com/semaphoreui/semaphore/releases


## 2.19.16-r2 (2026-10-08)

- Update to upstream v2.19.16
- Upstream release notes: https://github.com/semaphoreui/semaphore/releases


## 2.19.12-r2 (2026-09-28)

Add-on-side revision (upstream stays **2.19.12**):

- Icon now ships as PNG (256×256) like every other add-on — the SVG-only icon did not render in the Home Assistant frontend store/app pages.

## 2.19.12-r1 (2026-09-28)

Add-on-side revision (upstream stays **2.19.12**):

- Fix first-run bootstrap under a real Supervisor: the bashio standalone shim is now sourced explicitly (it is a sourcing library, not a script interpreter), and the init script aborts on errors. Previously `semaphore users add` could run with an empty password when the interpreter-mode shim did not define the bashio functions.

## 2.19.12 (2026-09-28)

Initial add-on release, packaging upstream Semaphore UI **2.19.12** (MIT).

Updated to upstream Semaphore UI **2.19.12**:

### Bogfixes

- Fixed bug with runner configuration on registration step.

[Full release notes](https://github.com/semaphoreui/semaphore/releases/tag/v2.19.12)

### Add-on packaging

- Wraps the official multi-arch image (ansible 13.x venv, terraform, opentofu, terragrunt, ssh stack) running unprivileged under tini
- Single-file SQLite database under `/data/semaphore` — Home Assistant backups cover everything; sessions and encrypted credentials persist across restarts
- First-run admin bootstrap: `admin_password` option or auto-generated credentials in `data/semaphore/admin_credentials.txt`
- Managed option surface: port, `max_parallel_tasks`, SMTP alerting, `non_admin_can_create_project`, `password_login_disable`, extra pip `requirements`, `env_vars` passthrough
- Daily upstream auto-update via the repo updater (version = upstream release, no local suffix)
