<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 3.13.0.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 3.13.0.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 3.13.0.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 3.13.0 (2026-12-16)

Updated to upstream BookOrbit **3.13.0**:

### Highlights

- **BookOrbit for Android is on Google Play**: Read ebooks, PDFs and comics, listen to audiobooks and follow read-alongs from your own server, with offline downloads and progress kept in step with the web, Kobo and KOReader.
- **Magazines get a place of their own**: Issues ordered by issue date, one page per magazine with a row per year; the "Files are magazine issues" library setting parses title, date and number from folder and file names.
- **New wordmark and galaxy sign-in pages**: A mark with a galaxy for the O; every sign-in page shows a galaxy in the current theme colors. The same galaxy is now the browser tab and app icon.
- **Rate books with CAWPILE**: Score characters, atmosphere, writing, plot, intrigue, logic and enjoyment; the stars are set from the average, and scores feed filters, sorting and Smart Scopes.

Initial version of this Home Assistant add-on, packaging BookOrbit 3.13.0 with an external PostgreSQL (pgvector) database.
