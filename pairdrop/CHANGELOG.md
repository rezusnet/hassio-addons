<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 1.11.3-ls153.2 (2026-12-23)

- Rebuild to ship the Supervisor 2026.07 manifest migration (`homeassistant: 2026.7.0`).

## 1.11.3-ls153.1 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 1.11.3-ls153 (2026-12-20)

Upstream image rebuild (`v1.11.3-ls152` → `v1.11.3-ls153`) — packaging / base-image refresh, no application changes (PairDrop **1.11.3**).


## 1.11.3-ls152 (2026-12-13)

Upstream image rebuild (`v1.11.3-ls151` → `v1.11.3-ls152`) — packaging / base-image refresh, no application changes (PairDrop **1.11.3**).


## 1.11.3-ls151 (2026-11-27)

Updated to upstream PairDrop **1.11.3** (image `v1.11.3-ls151`):

### Enhancements
- Changed language buttons to sort by language code

### Fixes
- Updated node dependencies
- Updated dependabot config and add Docker and github-actions
- Added Persian to RTL languages
- Fixed language button titles for Chinese language variants (@dday55)

### Languages
- New language Azerbaijani
- New language Bengali (@sarf137inverse)
- New language Greek
- New language Finnish
- New language Malayalam (@sreeroop)
- New language Portuguese
- New language Slovenian
- New language Serbian
- New language Swedish
- New language Telugu (@agnivesh13)
- New language Thai
- New language Uzbek
- New language Vietnamese

[Full release notes](https://github.com/schlagmichdoch/PairDrop/releases/tag/v1.11.3)


## 1.11.2-ls150 (2026-11-15)

Upstream image rebuild (`v1.11.2-ls149` → `v1.11.2-ls150`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls149 (2026-11-01)

Upstream image rebuild (`v1.11.2-ls148` → `v1.11.2-ls149`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls148 (2026-10-25)

Upstream image rebuild (`v1.11.2-ls147` → `v1.11.2-ls148`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls147 (2026-10-18)

Upstream image rebuild (`v1.11.2-ls146` → `v1.11.2-ls147`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls146 (2026-10-11)

Upstream image rebuild (`v1.11.2-ls145` → `v1.11.2-ls146`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls145 (2026-09-27)

Upstream image rebuild (`v1.11.2-ls144` → `v1.11.2-ls145`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).


## 1.11.2-ls144 (2026-09-13)

Upstream image rebuild (`1.11.2-ls143` → `1.11.2-ls144`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls143 (2026-08-02)

Upstream image rebuild (`1.11.2-ls142` → `1.11.2-ls143`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls142 (2026-07-26)

Upstream image rebuild (`1.11.2-ls141` → `1.11.2-ls142`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls141 (2026-07-19)

Upstream image rebuild (`1.11.2-ls140` → `1.11.2-ls141`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls140 (2026-07-12)

Upstream image rebuild (`1.11.2-ls139` → `1.11.2-ls140`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls139 (2026-06-28)

Upstream image rebuild (`1.11.2-ls138` → `1.11.2-ls139`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls138 (2026-05-19)

Upstream image rebuild (`1.11.2-ls137` → `1.11.2-ls138`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-ls137 (2026-05-12)

Upstream image rebuild (`1.11.2-27` → `1.11.2-ls137`) — packaging / base-image refresh, no application changes (PairDrop **1.11.2**).

## 1.11.2-27 (2026-05-07)

- DELETE LSIO s6-overlay svc-pairdrop service from image
- Prevents LSIO's original `npm start` from running alongside our service
- Root cause: LSIO s6-overlay always starts original service, COPY doesn't remove files

## 1.11.2-26 (2026-05-07)

- Use Supervisor-managed init (`init: true`) instead of LSIO S6 overlay
- Simple run script in `/etc/services.d/pairdrop/run`
- Minimal Dockerfile (no LSIO scripts, no sed patching)
- Bypasses LSIO's S6 overlay entirely

## 1.11.2-23 (2026-05-07)

- Custom run script (replaces LSIO's, no more sed-patching)
- Diagnostic output: process list, port status before/after start
- Port 3000 cleanup: kill holder + wait before starting node
- Improved finish script with diagnostic output
- Removed npm (uses node directly)

## 1.11.2-22 (2026-05-07)

- Full patched version with --no-cache builder
- sed: npm start → node server/index.js (fix orphaned child process)
- 99-run.sh: init only (no duplicate node start)
- finish script: wait for port 3000 release before restart
- No host_network (bridge networking to avoid port conflicts)

## 1.11.2-20 (2026-05-07)

- Fix 99-run.sh: remove duplicate node server start (was causing EADDRINUSE)
- 99-run.sh now only does initialization; S6 svc-pairdrop/run starts the server

## 1.11.2-19 (2026-05-07)

- Remove host_network to fix port 3000 conflict with Grafana
- Use bridge networking with ingress-only access

## 1.11.2-18 (2026-05-07)

- Fix builder: add --no-cache to prevent stale Docker buildx cache on self-hosted runners
- Revert to LSIO sed-based Dockerfile (sonarr pattern)
- This version should ACTUALLY rebuild both architectures

## 1.11.2-17 (2026-05-07)

- Switch to non-LSIO pattern (init: true, standalone PairDrop install)
- Install PairDrop directly instead of using LSIO base image
- Use 99-run.sh with ha_entrypoint.sh pattern

## 1.11.2-16 (2026-05-07)

- Rewrite Dockerfile to use sed-based approach (matching sonarr pattern)
- Patch existing LSIO run file in-place instead of COPY replacement
- Remove host_network, use bridge networking with ingress

## 1.11.2-15 (2026-05-07)

- Debug build: diagnostic only, no node start

## 1.11.2-14 (2026-05-07)

- Debug build: add process/port diagnostics to run script

## 1.11.2-13 (2026-05-07)

- Remove host_network to fix EADDRINUSE crash loop (conflict with Grafana on port 3000)
- Switch to bridge networking with ingress-only access by default
- Port 3000/tcp is now optional (null by default, ingress recommended)

## 1.11.2-12 (2026-05-07)

- Fix EADDRINUSE crash loop: add finish script that waits for port 3000 release
- Add port availability pre-check in run script before starting node
- Wait up to 30s for port to be freed on both start and finish

## 1.11.2-11 (2026-05-07)

- Fix shebang: use `#!/usr/bin/with-contenv bash` + source bashio-standalone.sh
  (`bashio` is not a valid interpreter, causing S6 run script to fail silently)

## 1.11.2-10 (2026-05-03)

- Fix EADDRINUSE: replace `npm start` with `node server/index.js` directly
  (npm spawns node as child; when S6 kills npm, orphaned node keeps port bound)

## 1.11.2-9 (2026-05-03)

- Fix hadolint: use COPY for svc-pairdrop/run instead of heredoc

## 1.11.2-8 (2026-05-03)

- Rewrite to pure LSIO pattern (init:false, S6 manages service lifecycle)
- Root cause of EADDRINUSE: both 99-run.sh AND S6 svc-pairdrop were starting the app
- Remove 99-run.sh, patch svc-pairdrop/run to read HA config via bashio
- Match sonarr/radarr pattern exactly

## 1.11.2-7 (2026-05-03)

- Experimental: diagnostic checks for S6 overlay removal

## 1.11.2-6 (2026-05-03)

- Replace /init (S6 binary) with passthrough script to prevent S6 overlay extraction at runtime

## 1.11.2-5 (2026-05-03)

- Same as 1.11.2-4: remove S6 overlay at build time, run node directly via tini
- New tag to force Supervisor image re-pull (Docker layer caching issue)

## 1.11.2-4 (2026-05-03)

- Remove S6 overlay at build time (Dockerfile), not runtime
- Run PairDrop directly via tini (no S6 service management)

## 1.11.2-3 (2026-05-03)

- Switch to non-LSIO pattern: remove S6 overlay, run node directly via tini
- Fixes EADDRINUSE crash loop caused by S6 compiled service database overriding custom run scripts

## 1.11.2-2 (2026-05-03)

- Fix crash loop: exec directly into node instead of npm (npm forks and exits, confusing S6)

## 1.11.2-1 (2026-05-03)

- Fix EADDRINUSE crash loop by providing custom svc-pairdrop/run script
- Properly handle S6 service lifecycle with cd before exec

## 1.11.2 (2026-05-03)

- Initial release based on PairDrop 1.11.2
- Uses linuxserver/docker-pairdrop as base image
- HA ingress via sidebar (ingress_stream)
- Peer-to-peer file sharing via WebRTC
- WebSocket fallback for VPN clients
- Rate limiting support
- SMB/CIFS network share mounting
- Local disk mounting (USB, SATA, NVMe)
- Custom environment variables
- AppArmor profile

### Upstream PairDrop 1.11.2

### Enhancements
- Speed up update process by skipping waiting and claiming currently open pages -> no need to close all tabs in order to get an update anymore
- Update Bluesky icon from square to butterfly
- Update node dependencies

### Fixes
- Prevent service-worker from responding with redirect (fixes #384)
- Fix: switch off twitter button via env var not possible (#388)
- Add missing files to paths that get cached upon sw installation

### Languages
- Translations updates from Hosted Weblate (Japanese)

[Full release notes](https://github.com/schlagmichdoch/PairDrop/releases/tag/v1.11.2)
