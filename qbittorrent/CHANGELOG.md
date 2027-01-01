<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 5.3.2_v2.1.3-ls498 (2027-01-01)

Upstream image rebuild (`5.3.2_v2.1.3-ls497` → `5.3.2_v2.1.3-ls498`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.2**).


## 5.3.2_v2.1.3-ls497 (2026-12-28)

Upstream image rebuild (`5.3.2_v2.1.3-ls496` → `5.3.2_v2.1.3-ls497`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.2**).


## 5.3.2_v2.1.3-ls496 (2026-12-25)

Updated to upstream qBittorrent **5.3.2** (image `5.3.2_v2.1.3-ls496`):

- BUGFIX: Correctly update item-by-path mapping on folder renamed (glassez) #25135
- BUGFIX: Ignore invalid port mapping handles (jsavyasachi) #25260
- BUGFIX: Suppress the misleading Qt translation warning for English (pederbe) #25453
- BUGFIX: Fix crash when exiting after downloads complete (droplet-gag-saint) #25459
- BUGFIX: Query torrent and files progress with the same granularity (glassez) #25474
- BUGFIX: Avoid separate event loop in RaisedMessageBox static methods (glassez) #25547
- BUGFIX: Fix crash when merging trackers to removed torrent (savef) #25556
- WEBUI: Open Transfers if the saved tab is hidden (ThanhNguyxn07) #25559
- WEBUI: Don't expire connections mid-request (zichen0116) #25563
- PLUGINS: Expose TorrentOperatingMode to Lua (glassez) #25418
- PLUGINS: Make ShareLimitsMode fields writable by Lua plugins (glassez) #25419
- PLUGINS: Fix Lua functions cannot be called with some argument types (glassez) #25430
- PLUGINS: Expose Tag to Lua (glassez) #25431
- WINDOWS: NSIS: Revise "start qBittorrent on Windows startup" (Chocobo1) #25342
- WINDOWS: NSIS: Prevent finish page re-entrancy hang (matheusmonteiro15) #25584
- MACOS: Fix deletion checkbox alignment (tirlarim) #25274

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.3.2)


## 5.3.1_v2.1.3-ls495.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 5.3.1_v2.1.3-ls495.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 5.3.1_v2.1.3-ls495.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 5.3.1_v2.1.3-ls495 (2026-12-21)

Upstream image rebuild (`5.3.1_v2.1.3-ls494` → `5.3.1_v2.1.3-ls495`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.1**).


## 5.3.1_v2.1.3-ls494 (2026-12-14)

Upstream image rebuild (`5.3.1_v2.1.3-ls493` → `5.3.1_v2.1.3-ls494`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.1**).


## 5.3.1_v2.1.3-ls493 (2026-12-13)

Upstream image rebuild (`5.3.1_v2.1.3-ls492` → `5.3.1_v2.1.3-ls493`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.1**).


## 5.3.1_v2.1.3-ls492 (2026-12-07)

Upstream image rebuild (`5.3.1_v2.1.3-ls491` → `5.3.1_v2.1.3-ls492`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.1**).


## 5.3.1_v2.1.3-ls491 (2026-11-29)

Upstream image rebuild (`5.3.1_v2.1.3-ls490` → `5.3.1_v2.1.3-ls491`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.1**).


## 5.3.1_v2.1.3-ls490 (2026-11-25)

Updated to upstream qBittorrent **5.3.1** (image `5.3.1_v2.1.3-ls490`):

- BUGFIX: Don't try to obtain pieces info when no metadata is available (glassez) #25070
- BUGFIX: Add mnemonic for Plugins menu item (vafada) #25111
- BUGFIX: Preserve encoded plus signs in HTTP queries (zepx) #25114
- BUGFIX: Treat a lockfile that names our own PID as stale (ghz-max) #25128
- BUGFIX: Correctly update item-by-path mapping on folder renamed (glassez) #25135
- BUGFIX: Fix unexpected drop behavior when dragging from Firefox on Windows (Chocobo1) #25140
- BUGFIX: Use system theme fallback icon for Open Destination Folder button (FTA7700) #25153
- BUGFIX: Fix content layout isn't applied on deduplicated filenames (glassez) #25183
- BUGFIX: Save search session after restoring it (droplet-gag-saint) #25196
- BUGFIX: Allow renaming files with invalid names (droplet-gag-saint) #25197
- BUGFIX: Ensure that recently queued jobs are performed before shutdown (glassez) #25215
- BUGFIX: Adopt "producer-consumer" pattern in file-based resume data storage (glassez) #25217
- BUGFIX: Fix WebTorrent trackers are rejected from magnet links (glassez) #25259
- BUGFIX: Fix performance statistics time units (Chocobo1) #25277
- WEBUI: Preserve web seed URLs when editing (c8dhjp4tyv-bit) #25096
- WEBUI: Let search plugins download their own results (Piccirello) #25107
- WEBUI: Insert translated strings as text instead of HTML (Piccirello) #25145
- WEBAPI: Fix torrent ID changed event is unhandled (glassez) #25080
- WEBAPI: Preserve metadata source URI encoding (zepx) #25113
- WINDOWS: NSIS: Fix wrong registry view (Chocobo1) #25179
- WINDOWS: NSIS: Remove leftover registry value (Chocobo1) #25180
- MACOS: Add Homebrew prefix for Apple Silicon to PATH (MaxSiominDev) #25132

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.3.1)


## 5.3.0_v2.1.3-ls489 (2026-11-24)

Upstream image rebuild (`5.3.0_v2.1.2-ls488` → `5.3.0_v2.1.3-ls489`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## 5.3.0_v2.1.2-ls488 (2026-11-23)

Upstream image rebuild (`5.3.0_v2.1.2-ls487` → `5.3.0_v2.1.2-ls488`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## 5.3.0_v2.1.2-ls487 (2026-11-09)

Upstream image rebuild (`5.3.0_v2.1.2-ls486` → `5.3.0_v2.1.2-ls487`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## 5.3.0_v2.1.2-ls486 (2026-11-02)

Upstream image rebuild (`5.3.0_v2.1.2-ls485` → `5.3.0_v2.1.2-ls486`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## 5.3.0_v2.1.2-ls485 (2026-10-26)

Upstream image rebuild (`libtorrentv1-5.3.0_v1.2.20-ls140` → `5.3.0_v2.1.2-ls485`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## libtorrentv1-5.3.0_v1.2.20-ls140 (2026-10-23)

Upstream image rebuild (`5.3.0_v2.1.2-ls484` → `libtorrentv1-5.3.0_v1.2.20-ls140`) — packaging / base-image refresh, no application changes (qBittorrent **5.3.0**).


## 5.3.0_v2.1.2-ls484 (2026-10-21)

Updated to upstream qBittorrent **5.3.0** (image `5.3.0_v2.1.2-ls484`):

- FEATURE: Add an option to match all share limits (glassez) #24043
- FEATURE: Put Email examples in placeholder text (Chocobo1) #23949
- FEATURE: Add support for widely used image types in HTTP server (Chocobo1) #23886
- FEATURE: Allow to filter torrent list by infohash (stalkerok) #23829
- FEATURE: Add "Copy path" in Content tab (vafada) #23973
- FEATURE: Don't overwrite config file when it has no write permission (Chocobo1) #23817
- FEATURE: Allow banning IP range (KagurazakaNyaa) #23157
- FEATURE: Enhance filename validation (cocopaw) #23386
- FEATURE: Allow monochrome tray icon to follow color mode (glassez) #24083
- FEATURE: Add "Queued tracker announces" session metric (Chocobo1) #24084
- FEATURE: Improve "Deletion confirmation" dialog (glassez) #24117
- FEATURE: Add scroll bars to Statistics dialog (Chocobo1) #24122
- FEATURE: Decide system tray icon color based on Windows color scheme (glassez) #24127
- FEATURE: Create a group for status bar related settings (Chocobo1) #24150
- FEATURE: Add 'request latency' metric to Statistics dialog (Chocobo1) #24152
- FEATURE: Add "Contribution" column to Peers list (aaron-kruse) #23989
- FEATURE: Add tooltips to email notification Options fields (LewpyUK) #24061
- FEATURE: Add 'Open Destination Folder' button to toolbar (FTA7700) #24090
- FEATURE: Implement `seeding_outgoing_connections` libtorrent setting (HanabishiRecca) #24158
- FEATURE: Add "Force start torrents" to filter context menus (aaron-kruse) #24260
- FEATURE: Improve management of torrent content (glassez) #24266
- FEATURE: Support multiple recipients for email notifications (LewpyUK) #24304
- FEATURE: Add support for magnet link 'so' parameter (glassez) #24336
- FEATURE: Add 'Ignore dotfiles' option in Torrent Creator (Chocobo1) #24346
- FEATURE: Implement 'Maximum outstanding block requests from a peer' setting (buroa) #24253
- FEATURE: Revamp .torrent files backup management (glassez) #24641
- FEATURE: Make Torrent Options dialog scrollable (AgentCent) #24644
- FEATURE: Add allow_multiple_connections_per_pid advanced setting (lzhzh1) #24684
- FEATURE: Add button to open Default Apps settings on Windows (Chocobo1) #24707
- FEATURE: Reference torrent "seed mode" by its exact name (glassez) #24724
- FEATURE: Add logging of IP ban alerts (Chocobo1) #24734
- FEATURE: Add 'Resize columns' action to 'Torrent Content Layout' dialog header (Chocobo1) #24735
- FEATURE: Detect redundant quotes from Python executable path (Chocobo1) #24740
- FEATURE: Add option to toggle closing search tabs with middle-click (thalieht) #24776
- FEATURE: Expose libtorrent setting for WebTorrent STUN server (Chocobo1) #24837
- FEATURE: Add I2P PeX setting (thalieht) #24870
- FEATURE: Add settings for I2P inbound/outbound length variance (thalieht) #24891
- FEATURE: Make disabled speed graphs warning clickable (M-Hassan-Raza) #24023
- FEATURE: Relax plugin versioning rule (Chocobo1) #25017
- BUGFIX: Fix Comment area background mismatch in Add New Torrent dialog (M-Hassan-Raza) #23916
- BUGFIX: Rename FYR Macedonia to North Macedonia (alphanumericcharter) #23825
- BUGFIX: Fix LineEdit dark corner artifacts on macOS (M-Hassan-Raza) #23909
- BUGFIX: Fix macOS delete shortcuts to match platform conventions (M-Hassan-Raza) #23908
- BUGFIX: Replace invisible toolbar spacers with visible separators on macOS (M-Hassan-Raza) #23905
- BUGFIX: Fix STARTTLS implementation (LewpyUK) #23838
- BUGFIX: Don't try to load zero size GeoIP database (orbisai0security) #24087

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.3.0)


## 5.2.4_v2.0.15-ls481 (2026-10-19)

Upstream image rebuild (`5.2.4_v2.0.15-ls480` → `5.2.4_v2.0.15-ls481`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.4**).


## 5.2.4_v2.0.15-ls480 (2026-10-12)

Upstream image rebuild (`libtorrentv1-5.2.4_v1.2.20-ls135` → `5.2.4_v2.0.15-ls480`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.4**).


## libtorrentv1-5.2.4_v1.2.20-ls135 (2026-09-29)

Updated to upstream qBittorrent **5.2.4** (image `libtorrentv1-5.2.4_v1.2.20-ls135`):

- BUGFIX: Enable links in add torrent comments (TurboTheTurtle) [#24604](https://github.com/qbittorrent/qBittorrent/pull/24604)
- BUGFIX: Resolve relative UI theme paths against config folder (vrubleg) [#24658](https://github.com/qbittorrent/qBittorrent/pull/24658)
- BUGFIX: Fix redefined signal (glassez) [#24679](https://github.com/qbittorrent/qBittorrent/pull/24679)
- BUGFIX: Skip processing of already being added torrent source (glassez) [#24743](https://github.com/qbittorrent/qBittorrent/pull/24743)
- BUGFIX: Close file descriptors when starting file manager (ValdikSS) [#24761](https://github.com/qbittorrent/qBittorrent/pull/24761)
- BUGFIX: Fix case-only renaming isn't applied (glassez) [#24852](https://github.com/qbittorrent/qBittorrent/pull/24852)
- BUGFIX: Fix crash when second instance is started during legal notice (glassez) [#24877](https://github.com/qbittorrent/qBittorrent/pull/24877)
- WEBUI: Add shared dialog for adding multiple torrents (Piccirello) [#24386](https://github.com/qbittorrent/qBittorrent/pull/24386)
- WEBUI: Do not select invisible rows in dynamicTable.js (vafada) [#24725](https://github.com/qbittorrent/qBittorrent/pull/24725)
- WEBUI: Escape add-torrent window title (RealFakeAccount) [#24726](https://github.com/qbittorrent/qBittorrent/pull/24726)
- WEBUI: Use safe property for setting element title (Chocobo1) [#24766](https://github.com/qbittorrent/qBittorrent/pull/24766)
- WEBUI: Only open http(s) URLs from RSS articles and search results (Piccirello) [#24790](https://github.com/qbittorrent/qBittorrent/pull/24790)
- WEBUI: Prevent in-place corruption in DynamicTable.loadColumnsOrder() (UgurGumushan) [#24809](https://github.com/qbittorrent/qBittorrent/pull/24809)
- WEBUI: Fixed ability to manually add peers (Chocobo1) [#24733](https://github.com/qbittorrent/qBittorrent/pull/24733)
- WEBUI: Fixed Preferences page crash with Italian locale (Chocobo1) [#24733](https://github.com/qbittorrent/qBittorrent/pull/24733)
- OTHER: Suppress useless compiler warning (Chocobo1) [#24814](https://github.com/qbittorrent/qBittorrent/pull/24814)

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.2.4)


## libtorrentv1-5.2.3_v1.2.20-ls134 (2026-09-28)

Upstream image rebuild (`5.2.3_v2.0.15-ls478` → `libtorrentv1-5.2.3_v1.2.20-ls134`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).


## 5.2.3_v2.0.15-ls478 (2026-09-26)

Upstream image rebuild (`5.2.3_v2.0.14-ls477` → `5.2.3_v2.0.15-ls478`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).


## 5.2.3_v2.0.14-ls477 (2026-09-21)

Upstream image rebuild (`5.2.3_v2.0.14-ls476` → `5.2.3_v2.0.14-ls477`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).


## 5.2.3_v2.0.14-ls476 (2026-09-14)

Upstream image rebuild (`5.2.3_v2.0.14-ls475` → `5.2.3_v2.0.14-ls476`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.14-ls475 (2026-09-07)

Upstream image rebuild (`5.2.3_v2.0.14-ls474` → `5.2.3_v2.0.14-ls475`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.14-ls474 (2026-08-31)

Upstream image rebuild (`5.2.3_v2.0.14-ls473` → `5.2.3_v2.0.14-ls474`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.14-ls473 (2026-08-24)

Upstream image rebuild (`5.2.3_v2.0.14-ls472` → `5.2.3_v2.0.14-ls473`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.14-ls472 (2026-08-17)

Upstream image rebuild (`5.2.3_v2.0.14-ls471` → `5.2.3_v2.0.14-ls472`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.14-ls471 (2026-08-11)

Upstream image rebuild (`5.2.3_v2.0.13-ls470` → `5.2.3_v2.0.14-ls471`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.13-ls470 (2026-08-10)

Upstream image rebuild (`5.2.3_v2.0.13-ls469` → `5.2.3_v2.0.13-ls470`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.13-ls469 (2026-07-20)

Upstream image rebuild (`5.2.3_v2.0.13-ls468` → `5.2.3_v2.0.13-ls469`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.13-ls468 (2026-07-13)

Upstream image rebuild (`5.2.3_v2.0.13-ls467` → `5.2.3_v2.0.13-ls468`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.13-ls467 (2026-07-09)

Upstream image rebuild (`5.2.3_v2.0.13-ls466` → `5.2.3_v2.0.13-ls467`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.3**).

## 5.2.3_v2.0.13-ls466 (2026-07-08)

Updated to upstream qBittorrent **5.2.3** (image `5.2.3_v2.0.13-ls466`):

- BUGFIX: Fix MIME header encoding in email to require ASCII (quinot) #24382
- BUGFIX: Fix potential invalid migration procedure (Chocobo1) #24502
- BUGFIX: Resolve relative UI theme paths (TurboTheTurtle) #24514
- BUGFIX: Clear transfer filters when sections collapse (TurboTheTurtle) #24517
- BUGFIX: Fix potential deadlock when database transaction failed (Chocobo1) #24542
- BUGFIX: Fix wrong torrent tracker conversion (Chocobo1) #24546
- BUGFIX: Fix wrong encoding for Web Seeds (Chocobo1) #24593
- BUGFIX: Use stricter parsing for Peer Address inputs (Chocobo1) #24595
- BUGFIX: Revise regex expression for parsing HTML links (Chocobo1) #24597
- WEBUI: Correctly escape CSS query selector so the UI won't break (vafada) #24539
- RSS: Fix feeds not following the specified interval (vafada) #24553
- SEARCH: Fix plugin counting when updating (Chocobo1) #24544
- WINDOWS: Avoid using invalid file attributes when renaming files (Chocobo1) #24543

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.2.3)

## 5.2.2_v2.0.13-ls465 (2026-07-06)

Upstream image rebuild (`5.2.2_v2.0.13-ls464` → `5.2.2_v2.0.13-ls465`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.2**).

## 5.2.2_v2.0.13-ls464 (2026-06-29)

Upstream image rebuild (`5.2.2_v2.0.13-ls463` → `5.2.2_v2.0.13-ls464`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.2**).

## 5.2.2_v2.0.13-ls463 (2026-06-22)

Upstream image rebuild (`5.2.2_v2.0.13-ls462` → `5.2.2_v2.0.13-ls463`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.2**).

## 5.2.2_v2.0.13-ls462 (2026-06-16)

Updated to upstream qBittorrent **5.2.2** (image `5.2.2_v2.0.13-ls462`):

- FEATURE: Use D-Bus to show file in file managers (Chocobo1) #24340
- BUGFIX: Fix friendlyUnitCompact precision calculation (vafada) #24323
- BUGFIX: Remove all top-level folders (glassez) #24333
- BUGFIX: Use proper API for checking exit status (Chocobo1) #24349
- BUGFIX: Delete stale lockfile when hostname mismatch (TurboTheTurtle, glassez) #24363
- BUGFIX: Fix wrong removal procedure of watched folder paths (Chocobo1) #24413
- BUGFIX: Don't reannounce before interface changes are applied (glassez) #24447
- BUGFIX: Use Latin script for Bosnian locale name (Andy Ye) #24342
- WEBUI: Fix performance of global checkbox toggling (tehcneko) #24316
- WEBUI: Fix Safari transfer list header misalignment (Piccirello) #24377
- WEBUI: Fix error when submitting magnet before metadata loads (Piccirello) #24378
- WEBUI: Use correct row id when updating Rss Downloader feed selection (Chocobo1) #24402
- WEBUI: Use SameSite=Lax for session cookie to fix cross-site login (Piccirello) #24422
- WEBUI: Bring back properties panel expand/collapse button (vafada) #24430
- WEBAPI: Only use X-Forwarded-Host header when reverse proxy support is enabled (Chocobo1) #24457
- RSSS: Fix "RSS Smart Episode Filter" RegEx (nathanon-akk, glassez) #24398
- RSS: Fix previously matched episode format (glassez) #24452
- WINDOWS: Fix Python fallback search path (TurboTheTurtle) #24325
- WINDOWS: NSIS: Allow to install x64 binary on ARM64 (Chocobo1) #24358

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.2.2)

## 5.2.1_v2.0.13-ls461 (2026-06-15)

Upstream image rebuild (`5.2.1_v2.0.13-ls460` → `5.2.1_v2.0.13-ls461`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.1**).

## 5.2.1_v2.0.13-ls460 (2026-06-09)

Upstream image rebuild (`5.2.1_v2.0.12-ls459` → `5.2.1_v2.0.13-ls460`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.1**).

## 5.2.1_v2.0.12-ls459 (2026-05-26)

Updated to upstream qBittorrent **5.2.1** (image `5.2.1_v2.0.12-ls459`):

- BUGFIX: Fix building with latest zlib (glassez) #24200
- BUGFIX: Remove old-format lockfile when starting (glassez) #24218
- BUGFIX: Prevent SSRF via HTTP redirection (AlexandrBlishun) #24270
- BUGFIX: Delete stale lockfile when machine-id mismatch (glassez) #24285
- BUGFIX: Fix handling of 'Accept-Encoding' header (glassez) #24286
- WEBUI: Avoid search downloader for magnet links (TurboTheTurtle) #24211
- WEBUI: Work around browser extension interfering with Add Torrent Dialog (vafada) #24240
- WEBUI: Filter all children of content root (vafada) #24243
- WEBAPI: Don't store API result between calls (beryxz) #24262
- RSS: Fix refresh is indefinitely called when there are no feeds (glassez) #24199
- SEARCH: Avoid proxy interfering with multiprocessing pool (Chocobo1) #24234

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.2.1)

## 5.2.0_v2.0.12-ls458 (2026-05-19)

Upstream image rebuild (`5.2.0_v2.0.12-ls455` → `5.2.0_v2.0.12-ls458`) — packaging / base-image refresh, no application changes (qBittorrent **5.2.0**).

## 5.2.0_v2.0.12-ls455 (2026-05-12)

Updated to upstream qBittorrent **5.2.0** (image `5.2.0_v2.0.12-ls455`):

- FEATURE: Show free disk space in status bar (glassez)
- FEATURE: Add control for 'hostname resolver cache expiry interval' (Chocobo1)
- FEATURE: Show info hash in log when a duplicate torrent is added (Chocobo1)
- FEATURE: Swap add file/link buttons on toolbar (lemantisee)
- FEATURE: Revise labels for 'duplicate torrent' actions (Chocobo1)
- FEATURE: Allow to pass torrent comment to external program (glassez)
- FEATURE: Revise Interface section layout in Options dialog (Chocobo1)
- FEATURE: Revise label wordings (Chocobo1)
- FEATURE: Allow to customize PiecesBar colors (glassez)
- FEATURE: Allow to customize ProgressBar color (glassez)
- FEATURE: Add option to make progress bar to follow torrent state color (vafada)
- FEATURE: Add option to disable torrent state colors (glassez)
- FEATURE: Allow to copy content paths of selected torrents (vafada)
- FEATURE: Restore default drag behavior in Torrent Content widget (loop-nop)
- FEATURE: Add Torrent Creator toolbar button (cocopaw)
- FEATURE: Allow to configure style and color scheme on all platforms (glassez)
- FEATURE: Add reboot option when downloads complete (bacek97)
- FEATURE: Implement separate (advanced) "Tracker status" filter (glassez)
- FEATURE: Calculate torrent pieces asynchronously (Chocobo1)
- FEATURE: Use subcategories unconditionally (glassez)
- FEATURE: Allow to set torrent share limits per category (glassez)
- FEATURE: Move torrents to parent category when category is removed (glassez)
- FEATURE: Persist additional trackers and load it on startup (vafada)
- FEATURE: Add "Created On" column to transfer list ((aaron-kruse))
- FEATURE: Add a small gap between progress bars (glassez)
- FEATURE: Add translations for Albanian, Bosnian, Kazakh, Nepali, Serbian (Latin)
- PERFORMANCE: Improve resume queue load performance (TheLQ)
- PERFORMANCE: Avoid copying resume data when loading torrents (glassez)
- BUGFIX: Fix crash when exiting immediately after adding a torrent (glassez)
- BUGFIX: Revise wordings related to SOCKS4 proxy (Chocobo1)
- BUGFIX: Remove dubious seeding time max value (glassez)
- BUGFIX: Make modifying log file perms best effort (Piccirello)
- BUGFIX: Reannounce DHT when reannouncing all trackers (Piccirello)
- BUGFIX: Block invalid file names when renaming torrent content (cocopaw)
- BUGFIX: Don't create lock file in internal data folders (glassez)
- BUGFIX: Log a critical error before aborting the app (glassez)
- BUGFIX: Raise connection max limits (Chocobo1)
- BUGFIX: Make the active torrents filter reflect actual transfers (HanabishiRecca)
- BUGFIX: Raise 'torrent share ratio' maximum limit (Chocobo1)
- BUGFIX: Use consistent text for "Do not download" priority (JohnVeness)
- BUGFIX: Fix incorrect save path when torrent is added from watched folder (glassez)
- BUGFIX: Change "Session" column headings to match non-"Session" (JohnVeness)
- BUGFIX: Fix fail to start seeding newly created torrent in Torrent Creator (Chocobo1)
- BUGFIX: Fix crash when exiting immediately after adding the torrent (glassez)
- BUGFIX: Fix crash due to invalid entry in ipfilter.dat (glassez)
- BUGFIX: Fix crash when closing app with AddNewTorrentDialog opened (glassez)
- WEBUI: Select next available search tab after closing last active tab with X button (sk0merko)
- WEBUI: Support creating new torrents (tehcneko)
- WEBUI: Add headers to RSS entry viewer (Chocobo1)
- WEBUI: Fix dark mode in RSS entry viewer (Chocobo1)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/qbittorrent/qBittorrent/releases/tag/release-5.2.0)

## 5.1.4-r3-ls452 (2026-05-01)

Upstream image rebuild (`5.1.4` → `5.1.4-r3-ls452`) — packaging / base-image refresh, no application changes (qBittorrent **5.1.4**).

## 5.1.4 (26-04-2026)

- Initial release based on qBittorrent 5.1.4
- Uses linuxserver/docker-qbittorrent as base image
- HA ingress via sidebar (ingress_stream)
- SMB/CIFS network share mounting
- Local disk mounting (USB, SATA, NVMe)
- Custom environment variables
- AppArmor profile for permissions
