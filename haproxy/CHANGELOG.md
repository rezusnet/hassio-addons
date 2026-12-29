<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 3.2.31 (2026-12-29)

- Update to upstream v3.2.31
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.31%22


## 3.2.29.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 3.2.29.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 3.2.29.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 3.2.29 (2026-12-22)

- Update to upstream v3.2.29
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.29%22


## 3.4.10 (2026-12-21)

- Update to upstream v3.4.10
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.10%22


## 3.5.1 (2026-12-19)

- Update to upstream v3.5.1
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.5.1%22


## 3.2.29 (2026-12-18)

- Update to upstream v3.2.29
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.29%22


## 3.5.0 (2026-12-16)

- Update to upstream v3.5.0
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.5.0%22


## 3.4.9 (2026-12-10)

- Update to upstream v3.4.9
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.9%22


## 3.5.0 (2026-12-04)

- Update to upstream v3.5.0
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.5.0%22


## 2.8.33 (2026-12-01)

- Update to upstream v2.8.33
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%222.8.33%22


## 3.0.31 (2026-11-20)

- Update to upstream v3.0.31
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.31%22


## 3.4.8 (2026-11-19)

- Update to upstream v3.4.8
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.8%22


## 3.2.26 (2026-11-10)

- Update to upstream v3.2.26
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.26%22


## 3.4.7 (2026-10-16)

- Update to upstream v3.4.7
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.7%22


## 3.0.30 (2026-10-15)

- Update to upstream v3.0.30
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.30%22


## 3.2.25 (2026-10-04)

- Update to upstream v3.2.25
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.25%22


## 3.0.29 (2026-09-30)

- Update to upstream v3.0.29
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.29%22


## 3.4.6 (2026-09-29)

- Update to upstream v3.4.6
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.6%22


## 3.2.24 (2026-09-27)

- Update to upstream v3.2.24
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.2.24%22


## 3.3.15 (2026-09-26)

- Update to upstream v3.3.15
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.3.15%22


## 3.4.5 (2026-09-25)

- Update to upstream v3.4.5
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.5%22


## 3.3.14 (2026-09-20)

- Update to upstream 3.3.14
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.3.14%22

## 3.4.4 (2026-08-31)

- Update to upstream 3.4.4
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.4%22

## 3.0.27 (2026-08-28)

- Update to upstream 3.0.27
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.27%22

## 3.0.26 (2026-07-31)

- Update to upstream 3.0.26
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.26%22

## 3.4.3 (2026-07-30)

- Update to upstream 3.4.3
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.3%22

## 3.0.25 (2026-07-08)

- Update to upstream 3.0.25
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.25%22

## 2.6.30-1 (2026-07-02)

- Bind frontends on IPv6 dual-stack sockets (`[::]:80`/`[::]:443 v4v6`) so the add-on accepts IPv4 and IPv6 clients, not just IPv4

## 2.6.30 (2026-06-27)

- Update to upstream 2.6.30
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%222.6.30%22

## 3.4.1 (2026-06-26)

- Update to upstream 3.4.1
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.1%22

## 2.8.24 (2026-06-20)

- Update to upstream 2.8.24
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%222.8.24%22

## 2.6.29 (2026-06-18)

- Update to upstream 2.6.29
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%222.6.29%22

## 3.4.0 (2026-06-04)

- Update to upstream 3.4.0
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.4.0%22

## 3.0.23 (2026-05-19)

- Update to upstream 3.0.23
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.0.23%22

## 3.3.10 (2026-05-12)

- Update to upstream 3.3.10
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.3.10%22

## 3.3.8 (2026-05-01)

- Update to upstream 3.3.8
- Upstream release notes: https://www.mail-archive.com/search?l=haproxy%40formilux.org&q=%223.3.8%22

## 3.3.7 (2026-04-25)

- Switch to official HAProxy Docker image as base
- Add updater.json for automatic version tracking
- Update config paths to match official image layout

## 1.0.1 (2026-04-21)

- Fix icon: use official HAProxy logo

## 1.0.0 (2026-04-21)

- Initial release
- SNI-based TLS routing on port 443
- Host-header based HTTP routing on port 80
- Configurable domain-to-backend routes via add-on options
- Default backends for unmatched traffic (NPM)
- Zero maintenance: no NPM modifications required
