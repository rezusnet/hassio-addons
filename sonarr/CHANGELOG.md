<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 4.0.20.3014-ls12 (2027-01-02)

Upstream image rebuild (`4.0.20.3014-ls11` → `4.0.20.3014-ls12`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls11 (2026-12-26)

Upstream image rebuild (`4.0.20.3014-ls10` → `4.0.20.3014-ls11`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls10.3 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 4.0.20.3014-ls10.2 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 4.0.20.3014-ls10.1 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 4.0.20.3014-ls10 (2026-12-22)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls10`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.3190-ls218 (2026-12-20)

Updated to upstream Sonarr **5.0.0.3190** (image `develop-5.0.0.3190-ls218`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9404
* Fixed: Indexers disabled longer than Retry-After by @bakerboy448 in https://github.com/Sonarr/Sonarr/pull/9362
* Fix key uniqueness for series delete and organize modals by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9402
* Bump .NET to 10.0.16 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9406
* Hide Slack webhook URLs in logs by @jayhemnani9910 in https://github.com/Sonarr/Sonarr/pull/9409
* New: MDBList Import List by @linaspurinis in https://github.com/Sonarr/Sonarr/pull/9281
* New: Custom OIDC Provider name for login button by @GiorgioMendieta in https://github.com/Sonarr/Sonarr/pull/9326
* Prevent update check failures from stopping all health checks from running by @kris-anderson in https://github.com/Sonarr/Sonarr/pull/9334
* Proxy health check failing when Sonarr's services return an error by @kris-anderson in https://github.com/Sonarr/Sonarr/pull/9335
* Fixed: Slow mount health check with large libraries by @AtakanUk in https://github.com/Sonarr/Sonarr/pull/9356
* Fixed: Stack TheTVDB source details on small screens by @NickWick13 in https://github.com/Sonarr/Sonarr/pull/9390
* Fixed: Season and episode monitored status not updating after toggling a season by @ljlongwing in https://github.com/Sonarr/Sonarr/pull/9400
* Statistics chart fixes by @chodeus in https://github.com/Sonarr/Sonarr/pull/9411
* Fixed: Episode order when selecting episodes for multiple files in Manual Import by @Ugoyo in https://github.com/Sonarr/Sonarr/pull/9414
* New: Write original language to Kodi (XBMC) / Emby series NFO by @sfmeijer in https://github.com/Sonarr/Sonarr/pull/9422
* Fixed: Slow housekeeping when cleaning up conflicting metadata files by @markus101 in https://github.com/Sonarr/Sonarr/pull/9429
* Fixed: Email notifications failing on macOS by @markus101 in https://github.com/Sonarr/Sonarr/pull/9431
* Fixed: Parsing release names with multiple alternate titles by @markus101 in https://github.com/Sonarr/Sonarr/pull/9432

### New Contributors
* @linaspurinis made their first contribution in https://github.com/Sonarr/Sonarr/pull/9281
* @GiorgioMendieta made their first contribution in https://github.com/Sonarr/Sonarr/pull/9326
* @kris-anderson made their first contribution in https://github.com/Sonarr/Sonarr/pull/9334
* @AtakanUk made their first contribution in https://github.com/Sonarr/Sonarr/pull/9356
* @NickWick13 made their first contribution in https://github.com/Sonarr/Sonarr/pull/9390
* @chodeus made their first contribution in https://github.com/Sonarr/Sonarr/pull/9411
* @Ugoyo made their first contribution in https://github.com/Sonarr/Sonarr/pull/9414
* @sfmeijer made their first contribution in https://github.com/Sonarr/Sonarr/pull/9422

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.3119...v5.0.0.3190

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.3190)


## 4.0.20.3014-ls10 (2026-12-19)

Upstream image rebuild (`4.0.20.3014-ls9` → `4.0.20.3014-ls10`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls9 (2026-12-12)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls9`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.3119-ls215 (2026-12-08)

Updated to upstream Sonarr **5.0.0.3119** (image `develop-5.0.0.3119-ls215`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9336
* Fixed: Duplicate extra file entries by @markus101 in https://github.com/Sonarr/Sonarr/pull/9338
* Fixed: WDTV and Roksbox metadata claiming unrelated XML files by @markus101 in https://github.com/Sonarr/Sonarr/pull/9339
* Fixed: Going back reset paged tables to page 1 by @markus101 in https://github.com/Sonarr/Sonarr/pull/9340
* Fixed: Fetch TMDb account lists by newest added by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9341
* Fixed: Scheduled tasks stopping after in-app restarts by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9345
* Fixed: Add timeout to ffprobe calls by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9346
* Fixed: Tag list not updating after adding or deleting a tag by @ljlongwing in https://github.com/Sonarr/Sonarr/pull/9347
* add namedseason tag to kodi/emby nfo by @stevietv in https://github.com/Sonarr/Sonarr/pull/9357
* Fixed: Parsing year in series title with multiple 4-digit numbers by @flo1t in https://github.com/Sonarr/Sonarr/pull/9360
* Fix NRE for removing unparseable release from queue by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9368
* feat: allow tv show matching via `TmdbId` by @tYiZQMr93eYPp in https://github.com/Sonarr/Sonarr/pull/9374
* Fixed: Repeatedly sending releases rejected by download client by @markus101 in https://github.com/Sonarr/Sonarr/pull/9382
* Add reason to on file delete for custom script by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9388
* Update Trakt OAuth URL by @markus101 in https://github.com/Sonarr/Sonarr/pull/9396
* Retry failing real HttpClient test by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9397

### New Contributors
* @flo1t made their first contribution in https://github.com/Sonarr/Sonarr/pull/9360
* @tYiZQMr93eYPp made their first contribution in https://github.com/Sonarr/Sonarr/pull/9374

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.3041...v5.0.0.3119

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.3119)


## 4.0.20.3014-ls8 (2026-12-05)

Upstream image rebuild (`4.0.20.3014-ls7` → `4.0.20.3014-ls8`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls7 (2026-11-29)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls7`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.3041-ls212 (2026-11-23)

Updated to upstream Sonarr **5.0.0.3041** (image `develop-5.0.0.3041-ls212`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9325
* New: Support virtiofs mounts in Disk Space by @warna720 in https://github.com/Sonarr/Sonarr/pull/9286
* Push series updates when episode monitored status changes by @ljlongwing in https://github.com/Sonarr/Sonarr/pull/9289
* Fixed: Toggling monitored from episode details on Wanted pages by @ljlongwing in https://github.com/Sonarr/Sonarr/pull/9293
* Display the Sonarr icon in ntfy notifications by @schoentoon in https://github.com/Sonarr/Sonarr/pull/9294
* Fixed: Wrong series used for On Import Complete when manually importing multiple downloads by @ecatuogno1 in https://github.com/Sonarr/Sonarr/pull/9297
* Fixed: OIDC login when userinfo returns an unparsable JSON Content-Type by @Pauwelz in https://github.com/Sonarr/Sonarr/pull/9316
* Improve image descriptions for screen readers by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9321
* Fixed: Exclude commentary streams from media info augmentation by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9322
* Add a skip link to the main content by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9323
* New: OIDC back-channel logout by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9324
* Fixed: Parsing languages on cultures with a dotless i (tr, az) by @menes97 in https://github.com/Sonarr/Sonarr/pull/9329
* Fix displaying season numbers in parse result by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9330
* Update Dapper and Npgsql, and bump FFprobe to 9.1 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9333

### New Contributors
* @warna720 made their first contribution in https://github.com/Sonarr/Sonarr/pull/9286
* @schoentoon made their first contribution in https://github.com/Sonarr/Sonarr/pull/9294
* @ecatuogno1 made their first contribution in https://github.com/Sonarr/Sonarr/pull/9297
* @Pauwelz made their first contribution in https://github.com/Sonarr/Sonarr/pull/9316
* @menes97 made their first contribution in https://github.com/Sonarr/Sonarr/pull/9329

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2997...v5.0.0.3041

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.3041)


## 4.0.20.3014-ls6 (2026-11-21)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls6`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.2997-ls210 (2026-11-18)

Updated to upstream Sonarr **5.0.0.2997** (image `develop-5.0.0.2997-ls210`):


### What's Changed
### Changes
* Fixed: Reject releases and imports that match multiple series by @markus101 in https://github.com/Sonarr/Sonarr/pull/9268
* Optimize calendar and series list by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9269
* Find season folder for nested anime files in multi-season packs by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9270
* Remove leftover Kometa translations by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9275
* Add accessible move controls to sortable lists by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9276
* Cleanse API keys in JSON-escaped query strings from logs by @jayhemnani9910 in https://github.com/Sonarr/Sonarr/pull/9287
* Fixed: Removing pending releases from queue via v3 API by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9292
* Fix getting items from Flood with an empty post-import tags setting by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9295
* Fix label for select with multi-languages in manual import by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9296
* Bump FFMpegCore to 6.0.0 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9300
* Bump .NET to 10.0.15 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9302
* Fixed: Table pagination by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9308
* Fix conditions by using the logical AND operator by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9314
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9280

### New Contributors
* @jayhemnani9910 made their first contribution in https://github.com/Sonarr/Sonarr/pull/9287

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2941...v5.0.0.2997

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2997)


## 4.0.20.3014-ls5 (2026-11-14)

Upstream image rebuild (`4.0.20.3014-ls4` → `4.0.20.3014-ls5`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls4 (2026-11-08)

Upstream image rebuild (`4.0.20.3014-ls3` → `4.0.20.3014-ls4`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls3 (2026-11-07)

Upstream image rebuild (`4.0.20.3014-ls2` → `4.0.20.3014-ls3`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls2 (2026-10-31)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls2`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.2870-ls205 (2026-10-30)

Updated to upstream Sonarr **5.0.0.2870** (image `develop-5.0.0.2870-ls205`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9224
* New: TMDb Import Lists by @dimac-h in https://github.com/Sonarr/Sonarr/pull/8997
* Display every season of multi-season packs by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9072
* Add Multi-Season Pack release type by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9073
* Calendar improvements on smaller screens by @markus101 in https://github.com/Sonarr/Sonarr/pull/9226
* Improve cleansing of long log messages by @markus101 in https://github.com/Sonarr/Sonarr/pull/9227
* Series search input refactor by @markus101 in https://github.com/Sonarr/Sonarr/pull/9228
* Add download context to queue action buttons by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9229
* Add release names to history and blocklist actions by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9230
* Fixed: Norwegian translations and date formats not working by @markus101 in https://github.com/Sonarr/Sonarr/pull/9232
* Bump github actions by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9233
* Fixed: Episode file details missing when opened from History or Queue by @markus101 in https://github.com/Sonarr/Sonarr/pull/9236

### New Contributors
* @dimac-h made their first contribution in https://github.com/Sonarr/Sonarr/pull/8997

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2838...v5.0.0.2870

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2870)


## develop-5.0.0.2838-ls204 (2026-10-28)

Updated to upstream Sonarr **5.0.0.2838** (image `develop-5.0.0.2838-ls204`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9212
* Suppress additional ImageSharp 3.x advisory by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9217
* Fixed: Clearing release group in Manual Import by @markus101 in https://github.com/Sonarr/Sonarr/pull/9209
* Import qBittorrent single-file torrents from root_path by @davidnewhall in https://github.com/Sonarr/Sonarr/pull/9211
* Add series names to library action buttons by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9213
* Add episode context to search button labels by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9214
* Clean MediaInfo interface after streams split by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9216
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9222
* Episode details redesign by @markus101 in https://github.com/Sonarr/Sonarr/pull/9206
* Fixed: Series index footer statistics by @stevietv in https://github.com/Sonarr/Sonarr/pull/9221
* Fix Trakt audio channels formatting by @connor-grady in https://github.com/Sonarr/Sonarr/pull/9215
* Warn before losing single-series edits on navigation or reload by @cpwasthere in https://github.com/Sonarr/Sonarr/pull/9218

### New Contributors
* @connor-grady made their first contribution in https://github.com/Sonarr/Sonarr/pull/9215
* @cpwasthere made their first contribution in https://github.com/Sonarr/Sonarr/pull/9218

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2800...v5.0.0.2838

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2838)


## develop-5.0.0.2800-ls203 (2026-10-26)

Updated to upstream Sonarr **5.0.0.2800** (image `develop-5.0.0.2800-ls203`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9204
* Bump .NET to 10.0.14 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9207
* Improve Calendar view and menu accessibility by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9189
* Give icon-only controls descriptive names by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9198
* Fix: iCal with All-Day events by @stevietv in https://github.com/Sonarr/Sonarr/pull/9201
* Fixed: Response type for v3 custom format schema by @rcdailey in https://github.com/Sonarr/Sonarr/pull/9202


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2785...v5.0.0.2800

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2800)


## develop-5.0.0.2785-ls202 (2026-10-25)

Updated to upstream Sonarr **5.0.0.2785** (image `develop-5.0.0.2785-ls202`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9183
* Split media info migration into batches for lower memory usage by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9095
* Add episode ordering message when edit is disabled by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9179
* Allow unmonitoring of seasons and episodes when series is unmonitored by @markus101 in https://github.com/Sonarr/Sonarr/pull/9185
* Fix: use /history/season endpoint when season number is present by @stevietv in https://github.com/Sonarr/Sonarr/pull/9190
* Fixed: Wildcard IP addresses in Allowed Hosts by @markus101 in https://github.com/Sonarr/Sonarr/pull/9193
* Fixed: Series column in Queue could wrap too aggressively by @markus101 in https://github.com/Sonarr/Sonarr/pull/9194
* Fix Wanted lists not refreshing after toggling monitored by @ljlongwing in https://github.com/Sonarr/Sonarr/pull/9195
* fix: increase queue, history and blocklist icons to 16 by @stevietv in https://github.com/Sonarr/Sonarr/pull/9196
* Remember Me for OIDC login by @markus101 in https://github.com/Sonarr/Sonarr/pull/9197

### New Contributors
* @ljlongwing made their first contribution in https://github.com/Sonarr/Sonarr/pull/9195

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2742...v5.0.0.2785

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2785)


## develop-5.0.0.2742-ls201 (2026-10-24)

Updated to upstream Sonarr **5.0.0.2742** (image `develop-5.0.0.2742-ls201`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9178
* New: Trakt Smart List import list by @vladjerca in https://github.com/Sonarr/Sonarr/pull/9027
* New: Option to send seed time as inactive seeding time limit to qBittorrent by @acalebratliff in https://github.com/Sonarr/Sonarr/pull/9034
* Remove legacy SeasonNumber from parsed episode info by @IonBazan in https://github.com/Sonarr/Sonarr/pull/9044
* Small Label Tweaks by @markus101 in https://github.com/Sonarr/Sonarr/pull/9171
* Run deploy after build only for upstream repository by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9172
* Improve screen reader feedback for form validation errors by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9175
* Fixed: Refreshing pending releases on removal by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9176
* Fix: use episode file count to calculate average size on disk by @stevietv in https://github.com/Sonarr/Sonarr/pull/9177
* Fixed: Interactive Search horizontal scrollbar only reachable at the bottom of results by @markus101 in https://github.com/Sonarr/Sonarr/pull/9180
* Fix styling of poster select by @markus101 in https://github.com/Sonarr/Sonarr/pull/9182
* Fix deepmerge state for array values by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9173

### New Contributors
* @vladjerca made their first contribution in https://github.com/Sonarr/Sonarr/pull/9027
* @acalebratliff made their first contribution in https://github.com/Sonarr/Sonarr/pull/9034

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2701...v5.0.0.2742

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2742)


## 4.0.20.3014-ls1 (2026-10-21)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls1`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.2701-ls199 (2026-10-20)

Updated to upstream Sonarr **5.0.0.2701** (image `develop-5.0.0.2701-ls199`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9156
* Improve form labels and modal headings for screen readers by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9134
* Fixed: On Import Complete notification could use wrong series by @markus101 in https://github.com/Sonarr/Sonarr/pull/9151
* Ignore command body when deserializing command resource by @markus101 in https://github.com/Sonarr/Sonarr/pull/9154
* Fix option key for Disabled For Localhost by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9158
* Improve quality group appearance when editing groups by @markus101 in https://github.com/Sonarr/Sonarr/pull/9159
* Fixed: Version header missing from API error responses by @cplieger in https://github.com/Sonarr/Sonarr/pull/9161
* Fix error trying to return episode file that didn't exist by @cplieger in https://github.com/Sonarr/Sonarr/pull/9162
* Status indicator caused extra scrolling on Chromium browsers by @markus101 in https://github.com/Sonarr/Sonarr/pull/9163
* Responsive Sidebar/Header by @markus101 in https://github.com/Sonarr/Sonarr/pull/9164
* Fixed: Series files were always moved after changing path by @markus101 in https://github.com/Sonarr/Sonarr/pull/9165
* Fix deleting of release profiles by @markus101 in https://github.com/Sonarr/Sonarr/pull/9169

### New Contributors
* @cplieger made their first contribution in https://github.com/Sonarr/Sonarr/pull/9161

**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2668...v5.0.0.2701

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2701)


## 4.0.20.3014-ls329 (2026-10-16)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls329`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)


## develop-5.0.0.2608-ls194 (2026-10-15)

Updated to upstream Sonarr **5.0.0.2608** (image `develop-5.0.0.2608-ls194`):


### What's Changed
### Changes
* Translations update from Servarr Weblate by @ServarrAdmin in https://github.com/Sonarr/Sonarr/pull/9103
* Bump .NET to 10.0.13 by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9104
* Fix: Defer series path update until file move completes by @kushiemoon-dev in https://github.com/Sonarr/Sonarr/pull/8799
* New: Fail torrents with rejected file extensions that qBittorrent skipped downloading by @markus101 in https://github.com/Sonarr/Sonarr/pull/9074
* Update incomplete/invalid issue messaging by @markus101 in https://github.com/Sonarr/Sonarr/pull/9087
* Address some initial v5 UI feedback by @markus101 in https://github.com/Sonarr/Sonarr/pull/9092
* Stay on series details page when the title slug changes during a refresh by @markus101 in https://github.com/Sonarr/Sonarr/pull/9105
* Don't start interactive search for episode until requested by @markus101 in https://github.com/Sonarr/Sonarr/pull/9106
* Fixed: Ignore download removing from download client by @markus101 in https://github.com/Sonarr/Sonarr/pull/9107
* Label queued download progress in Calendar and Series views by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9108
* Show Test All results on download client cards by @coopa11y in https://github.com/Sonarr/Sonarr/pull/9109
* Consider unknown series queue items filter in queue status count by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/9114
* New: Fail executables and potentially dangerous files by default for most indexers by @markus101 in https://github.com/Sonarr/Sonarr/pull/9093


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v5.0.0.2569...v5.0.0.2608

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v5.0.0.2608)


## 4.0.20.3014-ls328 (2026-10-13)

Upstream image rebuild (`4.0.20.3014-ls327` → `4.0.20.3014-ls328`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls327 (2026-10-10)

Upstream image rebuild (`4.0.20.3014-ls326` → `4.0.20.3014-ls327`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls326 (2026-09-26)

Upstream image rebuild (`4.0.20.3014-ls325` → `4.0.20.3014-ls326`) — packaging / base-image refresh, no application changes (Sonarr **4.0.20.3014**).


## 4.0.20.3014-ls325 (2026-09-17)

Updated to upstream Sonarr **4.0.20.3014** (image `4.0.20.3014-ls325`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826
* Fixed: Avoid checking for free space if other specifications fail first by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8867


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2979...v4.0.20.3014

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3014)

## 4.0.19.2979-ls324 (2026-09-12)

Updated to upstream Sonarr **4.0.19.2979** (image `4.0.19.2979-ls324`):


### What's Changed
### Changes
* Fixed: Basic auth for qBittorrent by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8747


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2971...v4.0.19.2979

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2979)

## develop-4.0.20.3012-ls191 (2026-09-10)

Updated to upstream Sonarr **4.0.20.3012** (image `develop-4.0.20.3012-ls191`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.3011...v4.0.20.3012

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.20.3012)

## develop-4.0.19.3011-ls190 (2026-09-07)

Updated to upstream Sonarr **4.0.19.3011** (image `develop-4.0.19.3011-ls190`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.3009...v4.0.19.3011

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.3011)

## 4.0.19.2979-ls323 (2026-09-05)

Updated to upstream Sonarr **4.0.19.2979** (image `4.0.19.2979-ls323`):


### What's Changed
### Changes
* Fixed: Basic auth for qBittorrent by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8747


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2971...v4.0.19.2979

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2979)

## develop-4.0.19.3009-ls189 (2026-08-31)

Updated to upstream Sonarr **4.0.19.3009** (image `develop-4.0.19.3009-ls189`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.3008...v4.0.19.3009

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.3009)

## develop-4.0.19.3008-ls188 (2026-08-30)

Updated to upstream Sonarr **4.0.19.3008** (image `develop-4.0.19.3008-ls188`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.3007...v4.0.19.3008

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.3008)

## 4.0.19.2979-ls322 (2026-08-22)

Upstream image rebuild (`4.0.19.2979-ls321` → `4.0.19.2979-ls322`) — packaging / base-image refresh, no application changes (Sonarr **4.0.19.2979**).

## 4.0.19.2979-ls321 (2026-08-08)

Updated to upstream Sonarr **4.0.19.2979** (image `4.0.19.2979-ls321`):


### What's Changed
### Changes
* Fixed: Basic auth for qBittorrent by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8747


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2971...v4.0.19.2979

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2979)

## develop-4.0.19.2997-ls183 (2026-08-05)

Updated to upstream Sonarr **4.0.19.2997** (image `develop-4.0.19.2997-ls183`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2995...v4.0.19.2997

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2997)

## develop-4.0.19.2995-ls182 (2026-07-28)

Updated to upstream Sonarr **4.0.19.2995** (image `develop-4.0.19.2995-ls182`):


### What's Changed
### Changes
* Jellyfin/Emby Connection Test and New Jellyfin Auth header by @markus101 in https://github.com/Sonarr/Sonarr/pull/8826


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.19.2991...v4.0.19.2995

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2995)

## develop-4.0.19.2991-ls181 (2026-07-26)

Updated to upstream Sonarr **4.0.19.2991** (image `develop-4.0.19.2991-ls181`):


### What's Changed
### Changes
* Fixed: Unexpected languages stored in DB will be treated as Unknown by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8810


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2978...v4.0.19.2991

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2991)

## 4.0.19.2979-ls320 (2026-07-18)

Upstream image rebuild (`4.0.19.2979-ls319` → `4.0.19.2979-ls320`) — packaging / base-image refresh, no application changes (Sonarr **4.0.19.2979**).

## 4.0.19.2979-ls319 (2026-07-10)

Upstream image rebuild (`4.0.19.2979-ls317` → `4.0.19.2979-ls319`) — packaging / base-image refresh, no application changes (Sonarr **4.0.19.2979**).

## 4.0.19.2979-ls317 (2026-07-04)

Upstream image rebuild (`4.0.19.2979-ls316` → `4.0.19.2979-ls317`) — packaging / base-image refresh, no application changes (Sonarr **4.0.19.2979**).

## 4.0.19.2979-ls316 (2026-06-27)

Updated to upstream Sonarr **4.0.19.2979** (image `4.0.19.2979-ls316`):


### What's Changed
### Changes
* Fixed: Basic auth for qBittorrent by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8747


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2971...v4.0.19.2979

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.19.2979)

## develop-4.0.18.2978-ls176 (2026-06-26)

Updated to upstream Sonarr **4.0.18.2978** (image `develop-4.0.18.2978-ls176`):


### What's Changed
### Changes
* Fixed: Basic auth for qBittorrent by @mynameisbogdan in https://github.com/Sonarr/Sonarr/pull/8747


**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.18.2976...v4.0.18.2978

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.18.2978)

## develop-4.0.18.2976-ls175 (2026-06-25)

Updated to upstream Sonarr **4.0.18.2976** (image `develop-4.0.18.2976-ls175`):




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.17.2975...v4.0.18.2976

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.18.2976)

## 4.0.17.2952-ls314 (2026-06-13)

Upstream image rebuild (`4.0.17.2952-ls313` → `4.0.17.2952-ls314`) — packaging / base-image refresh, no application changes (Sonarr **4.0.17.2952**).

## 4.0.17.2952-ls313 (2026-06-06)

Upstream image rebuild (`4.0.17.2952-ls312` → `4.0.17.2952-ls313`) — packaging / base-image refresh, no application changes (Sonarr **4.0.17.2952**).

## 4.0.17.2952-ls312 (2026-05-24)

Upstream image rebuild (`4.0.17.2952-ls311` → `4.0.17.2952-ls312`) — packaging / base-image refresh, no application changes (Sonarr **4.0.17.2952**).

## 4.0.17.2952-ls311 (2026-05-12)

Upstream image rebuild (`4.0.17.2952-ls309` → `4.0.17.2952-ls311`) — packaging / base-image refresh, no application changes (Sonarr **4.0.17.2952**).

## 4.0.17.2952-ls309 (2026-05-01)

Upstream image rebuild (`4.0.17.2952` → `4.0.17.2952-ls309`) — packaging / base-image refresh, no application changes (Sonarr **4.0.17.2952**).

## 4.0.17.2952 (26-04-2026)

- Initial release based on Sonarr 4.0.17.2952
- Uses linuxserver/docker-sonarr as base image
- HA ingress via sidebar (ingress_stream)
- SMB/CIFS network share mounting
- Local disk mounting (USB, SATA, NVMe)
- Custom environment variables
- AppArmor profile for media server permissions

### Upstream Sonarr 4.0.17.2952




**Full Changelog**: https://github.com/Sonarr/Sonarr/compare/v4.0.16.2944...v4.0.17.2952

[Full release notes](https://github.com/Sonarr/Sonarr/releases/tag/v4.0.17.2952)
