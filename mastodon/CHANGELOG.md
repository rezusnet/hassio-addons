<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 5.0.4-ls236 (2027-01-01)

Upstream image rebuild (`v5.0.4-ls235` → `v5.0.4-ls236`) — packaging / base-image refresh, no application changes (Mastodon **5.0.4**).


## 5.0.4-ls235 (2026-12-25)

Upstream image rebuild (`v5.0.4-ls234` → `v5.0.4-ls235`) — packaging / base-image refresh, no application changes (Mastodon **5.0.4**).


## 5.0.4-ls234.4 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 5.0.4-ls234.3 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 5.0.4-ls234.2 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 5.0.4-ls234.1 (2026-12-21)

- Fix `build.json` image pins drifting behind the add-on version: builds now track the latest upstream image, matching the `lsio-latest` update strategy.
- Correct documentation: fixed host ports under host networking, PostgreSQL prerequisite, privileges note.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 5.0.4-ls234 (2026-12-19)

Updated to upstream Mastodon **5.0.4** (image `v5.0.4-ls234`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security
- Update Node.js version in containers to 26.15.1 to fix [a critical vulnerability](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability). If you are not using the official containers and run Node.js 26, please update your Node.js version to get the fix.

### Fixed

- Fix images in media gallery grid are stacked vertically (#42435 by @diondiondion)
- Fix bad contrast in highlighted search suggestions (#42442 by @diondiondion)
- Fix missing back button on search page/column (#42438 by @diondiondion)
- Fix column title focus ring shown in cases it should not (#42425 by @diondiondion)

### Upgrade notes

To get the code for v5.0.4, use `git fetch && git checkout v5.0.4`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v5.0.0.

- Ruby: 4.0
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.2 or newer
- Node: 24 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 5.0.3.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [5.0.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.4)


## 5.0.3-ls233 (2026-12-18)

Updated to upstream Mastodon **5.0.3** (image `v5.0.3-ls233`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Fix FEP-8b32 EdDSA proof bypass (high severity, [GHSA-g9cx-w6x4-9hmq](https://github.com/mastodon/mastodon/security/advisories/GHSA-g9cx-w6x4-9hmq))
- Fix LDAP and PAM authentication bypassing Webauthn 2FA and other security measures (high severity, [GHSA-32f6-v6fv-7vfh](https://github.com/mastodon/mastodon/security/advisories/GHSA-32f6-v6fv-7vfh))
- Fix canonical email blocks not normalizing domain names (moderate severity, [GHSA-w3cq-4mh9-vh4c](https://github.com/mastodon/mastodon/security/advisories/GHSA-w3cq-4mh9-vh4c))

### Fixed

- Fix link card images not showing up (#42418 by @ChaosExAnima)
- Fix admin accounts table colors not being applied properly (from #42394 by @diondiondion)
- Fix missing tooltip on post timestamp, improve post date screen reader label (#42390 by @diondiondion)
- Fix multiple CSS compatibility issues with old browsers (#42411 by @diondiondion)
- Fix tag length limit preventing changes on already-known tags (#42393 by @ClearlyClaire)
- Fix button styling in media modal (#42391 and #42419 by @ChaosExAnima)
- Fix posts not always being scrolled into view when opened (#42384 by @diondiondion)
- Fix profile directory not returning a 404 when disabled (#42374 by @ClearlyClaire)
- Fix page scrolling down when opening the composer on iPhone (#42372 by @diondiondion)
- Fix several compatibility issues with the Content Warning blur styles (#42371 by @ChaosExAnima)
- Fix misaligned “Show media” button for link embeds (#42336 by @ChaosExAnima)

### Changed

- Change icon for Custom Feeds to avoid confusion with the RSS icon (#42420 by @diondiondion)

### Upgrade notes

To get the code for v5.0.3, use `git fetch && git checkout v5.0.3`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v5.0.0.

- Ruby: 4.0
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.2 or newer
- Node: 24 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 5.0.2.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [5.0.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.3)


## 5.0.2-ls232 (2026-12-15)

Updated to upstream Mastodon **5.0.2** (image `v5.0.2-ls232`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Fix search index ingestion denial of service (#42329 and #42332 by @ClearlyClaire and @rixx)
- Updated dependencies

### Added

- Add support for `revoked` and `expires` to FEP-521a keypairs (#42194 by @ClearlyClaire)

### Fixed

- Fix color of media modal boost button (#42342 by @ChaosExAnima)
- Fix account gallery badges (#42340 by @ChaosExAnima)
- Fix account names exceeding autosuggest width (#42334 by @ChaosExAnima)

### Upgrade notes

To get the code for v5.0.2, use `git fetch && git checkout v5.0.2`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v5.0.0.

- Ruby: 4.0
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.2 or newer
- Node: 24 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 5.0.1.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [5.0.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.2)


## 5.0.1-ls231 (2026-12-11)

Updated to upstream Mastodon **5.0.1** (image `v5.0.1-ls231`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

This release features various bugfixes and a few user interface tweaks. We are aware that there is more to do, and we are working on it.

### Security

- Fix open redirect ([GHSA-38fc-4fgh-83hr](https://github.com/mastodon/mastodon/security/advisories/GHSA-38fc-4fgh-83hr), low severity, #42218 by @ClearlyClaire)
- Update dependencies

### Addded

- Add vendored file for VCDI 2.0 JSON-LD context (#42144 by @ClearlyClaire)

### Fixed

- Fix missing navigation link to Wrapstodon (#42256 by @ChaosExAnima)
- Fix single-column width limit not applying to menu items (#42034 by @mjankowski)
- Fix account handles appearing reversed in right-to-left languages (#42143 by @ijeffreyboyi-dot)
- Fix non-functional users being allowed to change quote interaction policies and revoke existing quotes (#42215 and #42231 by @ClearlyClaire and @RealThanhNguyxn)
- Fix mascot overlaping with controls in standalone composer (#42208 by @ChaosExAnima)
- Fix content warning/filter toggle keyboard shortcut (`x`) (#42213 by @ChaosExAnima)
- Fix inserting emojis in empty profile fields (#42207 by @ChaosExAnima)
- Fix profile field values suggested length limit being used as a hard limit (#42199 by @mjankowski)
- Fix conversations not always being sorted consistently (#42073 by @ChaosExAnima)
- Fix lost focus after mobile menu actions (#42182 by @rollecode)
- Fix the link to view all followed tags (#42179 by @CyberTailor)
- Fix `recommended` label in form component (#42120 by @mjankowski)
- Fix error when Redis password or username contains `/`, `?` or `#` (#42142 by @ClearlyClaire)
- Fix "0 unread" count on notifications page when "Mark as read" is available (#42141 by @diondiondion)
- Fix boost menu not allowing quote of posts received through public timeline streaming (#42096 by @FFederi)
- Fix some buttons shifting slightly when loading (#42119 by @diondiondion)
- Fix page scrolling to top when opening inline search (#42110 by @diondiondion)
- Fix invisible navigation sidebar on iPad Mini (#42105 and #42118 by @diondiondion)
- Fix long e-mail addresses overflowing in about page (#42076 by @mjankowski)

### Changed

- Change alt text modal to autofocus text entry (#42241 by @ChaosExAnima)
- Change icon and label of the “Share” button when it offers copying (#42190 by @ChaosExAnima)
- Change order of moderation/administration sidebar links and add them to the collapsed sidebar (#42140 by @ClearlyClaire)
- Change keyboard shortcuts (`/` or `s`) to open inline search (#42117 by @diondiondion)

### Upgrade notes

To get the code for v5.0.1, use `git fetch && git checkout v5.0.1`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v5.0.0.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.1)


## 5.0.0-ls229 (2026-12-05)

Upstream image rebuild (`v5.0.0-ls228` → `v5.0.0-ls229`) — packaging / base-image refresh, no application changes (Mastodon **5.0.0**).


## 5.0.0-ls228 (2026-12-04)

Updated to upstream Mastodon **5.0.0** (image `v5.0.0-ls228`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation\
ℹ️ Requires streaming server restart\
ℹ️ Requires database migrations

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### New web interface

**Mastodon has a new look!**

This version contains a redesign of Mastodon's web interface. This includes a refreshed visual design (with a new color theme setting to personalise it further), a new page layout and a new composer.

This is only the start of the journey and this version is laying out the basis for many new things to come.

You can read all about it in our [dedicated blog post](https://blog.joinmastodon.org/2026/10/5.0-a-closer-look/).

### Security

- Fix LD-Signature verification bypass ([GHSA-5j82-r5fw-73xp](https://github.com/mastodon/mastodon/security/advisories/GHSA-5j82-r5fw-73xp))

### Added

- **Add creator controls for relays** (#41636 by @Gargron)
  - When your admin has configured opt-in relays on your server, you can decide whether to share your public posts with them using the controls in the "Privacy and reach" area of the settings. You can change your choice at any time. If you stop sharing, the relay is notified via a block activity so it can clean up data if needed.
  - For setup steps and a list of suggested relays, see additional guidance [in new Relays documentation page](https://docs.joinmastodon.org/admin/relays/)
- Add `ES_API_KEY` environment variable for authenticating to Elasticsearch with an API key (#41836 by @e-nomem)
- Add forwarding of activities with FEP-8b32 Object Integrity Proofs (#41856 by @ClearlyClaire)
- Add ability to opt out of interaction stats in feeds (#41561 by @ClearlyClaire)
- Add admin setting for customizing robots.txt, and add more AI user agents to the default one (#41496 by @Gargron)
- Add [schema.org](http://schema.org/) markup to SEO-enabled profiles and replies (#41505 and #41656 by @Gargron)
- Add collection limits to `/api/v2/instance` (#41680 by @oneiros)
- Add a setting to pick a color theme for the web interface (#41088, #41094, #41153 by @diondiondion and @ClearlyClaire)
- Add a user setting to have the Content Warning field on by default (#40824 by @ClearlyClaire)
- Add a user setting to hide your own posts and boosts (#40813 and #40867 by @arte7)
  - Your own boosts are now hidden by default.
- Add ability to follow hashtag from the menu (#40640 by @ChaosExAnima)
- **Add new Server Health admin page** (#41101, #41282, #41792, #41750 and #41943 by @jhbabon and @mjankowski)
  - Includes a new API endpoint: `/api/v2/admin/server_checks`
- **Add bloom filters to limit which servers account deletion notices are sent to** (#40283 by @ClearlyClaire)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v5.0.0)


## 4.7.6-ls227 (2026-11-30)

Upstream image rebuild (`v4.7.6-ls226` → `v4.7.6-ls227`) — packaging / base-image refresh, no application changes (Mastodon **4.7.6**).


## 4.7.6-ls226 (2026-11-27)

Upstream image rebuild (`v4.7.6-ls225` → `v4.7.6-ls226`) — packaging / base-image refresh, no application changes (Mastodon **4.7.6**).


## 4.7.6-ls225 (2026-11-20)

Updated to upstream Mastodon **4.7.6** (image `v4.7.6-ls225`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

This release is made primarily to update Ruby in our docker container images to fix [multiple critical security issues](https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string/). It is critical to update if you use our docker container images.

If you are not using our docker container images, please make sure you use Ruby 4.0.10, 3.4.13, 3.3.14 or newer.

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Default Ruby version has been updated

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Updated dependencies `ruby`, `puma`, `rails`, `sanitize`, `msgpack` and `omniauth`

### Fixed

- Fix missing `featuredCollections` definition to JSON-LD context (#41728 by @oneiros)
- Fix improper use of translation strings in email notification unsubscription page (#41555 by @ClearlyClaire)
- Fix missing dropdown label in admin audit log (#41301 by @e-nomem)

### Upgrade notes

To get the code for v4.7.6, use `git fetch && git checkout v4.7.6`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.5.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.7.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. If you are using `rbenv`, [update the list of available versions](https://github.com/rbenv/ruby-build/wiki#updating-ruby-build) and install the proper Ruby version by doing `RUBY_CONFIGURE_OPTS=--with-jemalloc rbenv install` in the Mastodon install directory (e.g. `/home/mastodon/live`)
2. Install dependencies with `bundle install` and `yarn install --immutable`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.6)


## 4.7.5-ls223 (2026-11-19)

Upstream image rebuild (`v4.7.5-ls222` → `v4.7.5-ls223`) — packaging / base-image refresh, no application changes (Mastodon **4.7.5**).


## 4.7.5-ls222 (2026-11-13)

Upstream image rebuild (`v4.7.5-ls221` → `v4.7.5-ls222`) — packaging / base-image refresh, no application changes (Mastodon **4.7.5**).


## 4.7.5-ls221 (2026-11-06)

Upstream image rebuild (`v4.7.5-ls220` → `v4.7.5-ls221`) — packaging / base-image refresh, no application changes (Mastodon **4.7.5**).


## 4.7.5-ls220 (2026-11-04)

Updated to upstream Mastodon **4.7.5** (image `v4.7.5-ls220`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Changelog

### Security

- Fix password authentication bypass for inactive accounts ([GHSA-3xjw-gv43-3w62](https://github.com/mastodon/mastodon/security/advisories/GHSA-3xjw-gv43-3w62))
- Fix DoS through JSON-LD compaction (#41482 by @ClearlyClaire, [GHSA-cf49-73r7-rxj6](https://github.com/mastodon/mastodon/security/advisories/GHSA-cf49-73r7-rxj6))
- Fix `Forwarded` header taking precedence over `X-Forwarded-For` (#41481 by @ClearlyClaire, [GHSA-qp4r-p842-mw5c](https://github.com/mastodon/mastodon/security/advisories/GHSA-qp4r-p842-mw5c))
  - If your reverse-proxy setup uses `Forwarded` instead of `X-Forwarded-For`, please make sure it ignores user-provided `X-Forwarded-For` headers.
  - If you are using our provided `nginx.conf`, please consider updating it.
- Updated dependencies, in particular to address security advisories in `addressable`, `loofah`, `rack`, and `rails-html-sanitizer`

### Changed

- Change invites use counts to not decrease if an invited user deletes their account (#41458 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.7.5, use `git fetch && git checkout v4.7.5`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.4.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.7.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.5)


## glitch-v4.7.4-ls360 (2026-10-31)

Upstream image rebuild (`v4.7.4-ls219` → `glitch-v4.7.4-ls360`) — packaging / base-image refresh, no application changes (Mastodon **4.7.4**).


## 4.7.4-ls219 (2026-10-30)

Updated to upstream Mastodon **4.7.4** (image `v4.7.4-ls219`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Default Ruby version has been updated
ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Fix insufficient ActivityPub identifier verification ([GHSA-288h-6j8h-6x5j](https://github.com/mastodon/mastodon/security/advisories/GHSA-288h-6j8h-6x5j))
- Added security challenge e-mail to users that try to log in after long period of inactivity (#40745 by @jhbabon)
- Updated dependencies, in particular to address security advisories in Ruby, NodeJS, `excon`, `css_parser`, `pghero`, and `sanitize`

### Fixed

- Fix inefficiency in some hashtag timeline queries (#41132 by @hugogameiro)
- Fix minor inefficiency in timeline deliveries (#41079 by @isidzukuri)
- Fix account timeline with `exclude_direct` also excluding followers-only posts for non-followed users (#41019 by @ClearlyClaire)
- Fix error in `dev:populate_sample_data` task (#40995 and #41051 by @isidzukuri and @mjankowski)
- Fix local collection item revocation not being properly federated (#40930 by @oneiros)

### Upgrade notes

To get the code for v4.7.4, use `git fetch && git checkout v4.7.4`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.3.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.7.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. If you are using `rbenv`, [update the list of available versions](https://github.com/rbenv/ruby-build/wiki#updating-ruby-build) and install the proper Ruby version by doing `RUBY_CONFIGURE_OPTS=--with-jemalloc rbenv install` in the Mastodon install directory (e.g. `/home/mastodon/live`)
2. Install dependencies with `bundle install` and `yarn install --immutable`
3. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
4. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.4)


## 4.7.3-ls218 (2026-10-23)

Upstream image rebuild (`v4.7.3-ls216` → `v4.7.3-ls218`) — packaging / base-image refresh, no application changes (Mastodon **4.7.3**).


## 4.7.3-ls216 (2026-10-16)

Upstream image rebuild (`glitch-v4.7.3-ls355` → `v4.7.3-ls216`) — packaging / base-image refresh, no application changes (Mastodon **4.7.3**).


## glitch-v4.7.3-ls355 (2026-10-09)

Upstream image rebuild (`glitch-v4.7.3-ls354` → `glitch-v4.7.3-ls355`) — packaging / base-image refresh, no application changes (Mastodon **4.7.3**).


## glitch-v4.7.3-ls354 (2026-10-04)

Upstream image rebuild (`v4.7.3-ls215` → `glitch-v4.7.3-ls354`) — packaging / base-image refresh, no application changes (Mastodon **4.7.3**).


## 4.7.3-ls215 (2026-10-02)

Updated to upstream Mastodon **4.7.3** (image `v4.7.3-ls215`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Update dependencies

### Added

- Add logging of account data removal (#40572 by @ClearlyClaire)
- Add link to homepage to 404 error page (#40369 by @diondiondion)

### Changed

- Change account self-deletion page to always ask to confirm username (#40576 and #40733 by @ClearlyClaire)

### Fixed

- Fix error handling for malformed webfinger subjects (#40731 by @ClearlyClaire)
- Fix threads leak by updating dependency aws-sdk-s3
- Fix occasional installation-time error by updating dependency yarn to v4.18.1 (#40722 by @renovate[bot])
- Fix inconsistent horizontal page padding between profile and profile editor (#40700 by @diondiondion)
- Fix server error on registration for wrong DOB (#40607 by @sudeeptarlekar)
- Fix quotes disclaimer disappearing on posts with no quote (#40587 by @crafkaz)
- Fix `POST /api/v1/accounts` still being accessible when `SSO_ACCOUNT_SIGN_UP` is set (#40681 by @ClearlyClaire)
- Fix reported statuses not being deleted after account deletion (#40650 by @ClearlyClaire)
- Fix mobile navigation covering up "Next step" button during onboarding (#40634 by @diondiondion)
- Fix rate limits not normalizing submitted e-mail addresses (#40658 by @Gargron)
- Fix moderators being able to issue a warning on moderators of higher position (#40646 by @ClearlyClaire)
- Fix deleted-because-of-suspension accounts being marked as manually deleted (#40645 by @ClearlyClaire)
- Fix description text overflowing on Overview landing page (#40272 by @diondiondion)
- Fix account avatar and header descriptions not being deleted when an account is deleted (#40621 by @ClearlyClaire)
- Fix deleted accounts not being removed from featured collections (#40623 by @ClearlyClaire)
- Fix `PreviewCardsStatus` records not being deleted on account deletion (#40624 by @ClearlyClaire)
- Fix z-index of PIP video player to be above the side panel (#40484 by @tribela)
- Fix replies order (#40481 by @OmmyZhang)
- Fix missing confirmation when leaving with an unsent post (#40478 by @crafkaz)
- Fix email footer spacing around custom footer text (#40440 by @mjankowski)

### Upgrade notes

To get the code for v4.7.3, use `git fetch && git checkout v4.7.3`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.2.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.3)


## 4.7.2-ls214 (2026-09-25)

Upstream image rebuild (`v4.7.2-ls213` → `v4.7.2-ls214`) — packaging / base-image refresh, no application changes (Mastodon **4.7.2**).


## 4.7.2-ls213 (2026-09-16)

Updated to upstream Mastodon **4.7.2** (image `4.7.2-ls213`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Changelog

### Security

- Temporarily disable HEIF support

### Fixes

- Fix relative privacy policy links in subscription emails (#40486 by @crafkaz)
- Fix canonical email blocks interfering with freezing or approving users (#40463 by @ClearlyClaire)
- Fix 500 error when trying to upload a non-custom-filter JSON import (#40449 and #40451 by @ClearlyClaire)
- Fix 500 error when submitting a status twice (#40439 by @ClearlyClaire)
- Fix self-deleted accounts not being un-deleted when using `tootctl accounts create --reattach` (#40430 by @mjankowski)
- Fix account deletion not deleting generated annual reports (#40394 by @ClearlyClaire)
- Fix notifications not being cleaned up when notification requests are deleted in bulk (#40393 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.7.2, use `git fetch && git checkout v4.7.2`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.0.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.7.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0).

1. Restart all Mastodon processes

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.2)

## 4.7.1-ls212 (2026-09-04)

Upstream image rebuild (`4.7.1-ls211` → `4.7.1-ls212`) — packaging / base-image refresh, no application changes (Mastodon **4.7.1**).

## 4.7.1-ls211 (2026-09-02)

Updated to upstream Mastodon **4.7.1** (image `4.7.1-ls211`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Changelog

### Security

- Fix password authentication bypass in 2FA auth for LDAP/PAM/SSO accounts ([GHSA-vx32-x96w-qq65](https://github.com/mastodon/mastodon/security/advisories/GHSA-vx32-x96w-qq65))
- Fix Denial of Service when processing pathological JSON-LD activities ([GHSA-vgm8-frgh-rh2v](https://github.com/mastodon/mastodon/security/advisories/GHSA-vgm8-frgh-rh2v))
- Fix disabled staff accounts still having access to admin API ([GHSA-62j4-hvj7-px3f](https://github.com/mastodon/mastodon/security/advisories/GHSA-62j4-hvj7-px3f))

### Fixes

- Fix invited-without-approval-bypass not being asked for a textual reason (#40332 by @ClearlyClaire)
- Fix email blocks domain filter not being kept through pagination (#40254 by @ClearlyClaire)
- Fix `config/` directory missing from Bootsnap precompilation options in Dockerfile (#40255 by @ClearlyClaire)
- Fix some of 4.7 migrations not re-running cleanly when interrupted (#40264 by @ClearlyClaire)
- Fix account creation failing on `ActiveRecord::Encryption` configuration in `mastodon:setup` rake task (#40275 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.7.1, use `git fetch && git checkout v4.7.1`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.7.0.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.7.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install`
2. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.1)

## 4.7.0-ls210 (2026-08-28)

Upstream image rebuild (`4.7.0-ls209` → `4.7.0-ls210`) — packaging / base-image refresh, no application changes (Mastodon **4.7.0**).

## 4.7.0-ls209 (2026-08-21)

Updated to upstream Mastodon **4.7.0** (image `4.7.0-ls209`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

This version introduces very few user-facing changes but substantially reworks Mastodon's internals to increase security, support new protocols, and pave the way for new features. Updating to this version will be required for zero-downtime migration to the upcoming Mastodon 5.0.

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation\
ℹ️ Requires streaming server restart\
ℹ️ Requires unusually long database migrations

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Added

- Add audit logs for Hashtags (#39473, #39337 and #39670 by @arte7)
- Add search field to admin ip blocks (#39404 by @arte7)
- Add notifications for out-of-support versions of Mastodon (#39732 and #39734 by @ClearlyClaire)
- Add Elasticsearch request timeout of 10s (can be overridden through `ES_QUERY_TIMEOUT`) (#40064 by @ClearlyClaire)
- Add ActivityPub attributes to current span when processing Activities (#40041 by @jhbabon)
- Add OTel span attribute to deprecated endpoints (#40030 by @jhbabon)
- Add default permission check to admin area (#39974 by @oneiros)
- Add uniqueness constraint on Account `uri` (#39882, #39999 and #39861 by @ClearlyClaire)
- Add new theme tokens `bg-blend`, `bg-highlight`, and `border-strong` (#39786 by @diondiondion)
- Add support for `Link` objects in `attachment` (FEP-8967) (#36104, #39977 and #39983 by @Gargron, @TheEssem and @shleeable)
  - Mastodon will use the first `Link` attachment, if any, as preview card.
  - If there is no `Link` attachment, Mastodon will still scan the message content's to populate one. This may change in a later release.
  - Mastodon sets a `Link` attachment for outgoing posts with a preview card.
- Add support for remote accounts changing handles (#39785, #39850, #39865 and #40045 by @ClearlyClaire)
  - ActivityPub actor `id` is now used as the primary identifier, instead of webfinger handle.
  - Remote actors that change handles are now renamed instead of a duplicate account being created then the two merged.
  - Mastodon does not offer its users to change handles yet.
  - The concept of “invalid handles” has been added to handle some edge cases. An account with an invalid handle
    is an account for which the handle cannot be currently verified, but is otherwise valid.
    In the REST API, they have their `username` and `domain` attribute overridden and this is made explicit through the [`invalid_handle` attribute](https://docs.joinmastodon.org/entities/Account/#invalid_handle).
- Add outgoing RFC9421 HTTP Message Signatures as fallback to earlier draft (#39756 by @ClearlyClaire)
- Change how local users' keypairs are stored (#39658, #39668, #39662, #39684, #39686, #39690 and #40138 by @ClearlyClaire)
  - This moves local users' keypairs to the dedicated table that was created in 4.6.
  - Private keys are now encrypted at rest, and the new infrastructure will allow for key rotation in the future.
- Add support for `expires` in Linked Data Signatures and Object Integrity Proofs (#39701 by @ClearlyClaire)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.7.0)

## 4.6.6-ls207 (2026-08-16)

Upstream image rebuild (`4.6.6-ls206` → `4.6.6-ls207`) — packaging / base-image refresh, no application changes (Mastodon **4.6.6**).

## 4.6.6-ls206 (2026-08-14)

Updated to upstream Mastodon **4.6.6** (image `4.6.6-ls206`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Changed

- Change `mastodon:setup` task warning about trademark to match `masto` but ignore subdomains (#40143 by @ClearlyClaire)

### Fixed

- Fix connection errors when processing `fediverse:creator` preventing creation of preview cards (#40135 by @ClearlyClaire)
- Fix Web UI being inaccessible with URLs ending with `.zip` (#40134 by @ClearlyClaire)
- Fix semitransparent background of picture-in-picture video player (#40132 by @diondiondion)
- Fix title tooltip appearing for fullscreen videos (#40127 by @diondiondion)
- Fix image preview too dark in alt text editor dialog (#40126 by @diondiondion)
- Fix domain block impact queries being rejected (#40122 by @ClearlyClaire)
- Fix mobile navigation scrolling to top while opening (#40042 by @sharlayan)
- Fix selected account being lost when creating a collection (#39897 and #40133 by @diondiondion and @sharlayan)

### Upgrade notes

To get the code for v4.6.6, use `git fetch && git checkout v4.6.6`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.6.5.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.6.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0).

### Non-Docker

1. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
2. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.6)

## 4.6.5-ls205 (2026-08-07)

Updated to upstream Mastodon **4.6.5** (image `4.6.5-ls205`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Fixed

- Fix Collection items being rejected because of incorrect attribute being read (#40052 by @shleeable)
- Fix typo in embedded quote handling code (#40049 by @shleeable)
- Fix account merging worker incorrectly merging `Appeal` and `AccountWarning` records (#39982 by @shleeable)
- Fix off-by-one in handling of updated remote posts allowing up to 5 attachments (#39978 by @shleeable)
- Fix collection items limit not being consistently applied (#39969 by @oneiros)
- Fix oversized profile image crop uploads (#39958 by @sharlayan)
- Fix emoji autocomplete sometimes suggesting emojis for earlier keystrokes (#39947 by @ChaosExAnima)

### Upgrade notes

To get the code for v4.6.5, use `git fetch && git checkout v4.6.5`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.6.4.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.6.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0).

### Non-Docker

1. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
2. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.5)

## 4.6.4-ls204 (2026-07-31)

Upstream image rebuild (`4.6.4-ls203` → `4.6.4-ls204`) — packaging / base-image refresh, no application changes (Mastodon **4.6.4**).

## 4.6.4-ls203 (2026-07-28)

Updated to upstream Mastodon **4.6.4** (image `4.6.4-ls203`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Fix incorrect permission enforcement ([GHSA-7jvv-fhmg-wpfw](https://github.com/mastodon/mastodon/security/advisories/GHSA-7jvv-fhmg-wpfw), [GHSA-hx34-2pfw-2qfj](https://github.com/mastodon/mastodon/security/advisories/GHSA-hx34-2pfw-2qfj))
- Fix SSRF protection bypass via IPv4-compatible IPv6 addresses ([GHSA-vwhj-3g83-v276](https://github.com/mastodon/mastodon/security/advisories/GHSA-vwhj-3g83-v276))
- Update dependencies

### Changed

- Change autosuggestions to include second word in web UI (#39622 and #39696 by @Gargron and @zunda)

### Fixed

- Fix being unable to vote in polls without an expiration date (#39949 by @ClearlyClaire)
- Fix performance of user-focused queries in admin dashboard (#39929 by @ClearlyClaire)
- Fix Web Push subscription deletion endpoint incorrectly expecting anti-CSRF tokens (#39918 by @ClearlyClaire)
- Fix `ActivityPub::Activity::Create` trying to re-create known statuses when author changes (#39916 by @ClearlyClaire)
- Fix typo in quotes list error handling (#39904 by @shleeable)
- Fix lax relevancy check in inbound activity processing (#39892 by @ClearlyClaire)
- Fix `Account::Merging` concern not supporting Quotes or Collections, refactor it (#39884 by @ClearlyClaire)
- Fix various emoji search issues (#39815 by @ChaosExAnima)
- Fix swapped order of "accept/reject" actions in follow requests (#39862 by @diondiondion)
- Fix suspended accounts not being removed from follow request count in `/api/v1/accounts/verify_credentials` (#39858 by @ClearlyClaire)
- Fix "Learn more" link target in column post privacy hint (#39829 by @diondiondion)
- Fix page refresh when trying to save custom profile fields (#39828 by @diondiondion)
- Fix followed tags not being properly cleaned up when an account is deleted (#39824 by @shleeable)
- Fix CW being copied to body when editing quote posts with empty text (#39823 and #39837 by @shleeable and @ClearlyClaire)
- Fix handling of `QuoteRequest` rejections when those can't be found by `id` (#39820 by @shleeable)
- Fix autofollow option being ignored in invite moderation interface (#39819 by @shleeable)
- Fix pagination overlapping announcement reactions bar (#39814 by @diondiondion)
- Fix very wide images overflowing posts horizontally (#39812 by @diondiondion)
- Fix collections not being removed when an account is deleted (#39809 by @oneiros)
- Fix account followed languages selector (#39801 by @ChaosExAnima)
- Fix error handling in `ActivityPub::ProcessFeaturedItemService` (#39787 by @ClearlyClaire)
- Fix display of past relative times (#39742 by @ClearlyClaire)
- Fix pinned post button width (#39724 by @ChaosExAnima)

### Upgrade notes

To get the code for v4.6.4, use `git fetch && git checkout v4.6.4`.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.4)

## 4.6.3-ls202 (2026-07-24)

Upstream image rebuild (`4.6.3-ls201` → `4.6.3-ls202`) — packaging / base-image refresh, no application changes (Mastodon **4.6.3**).

## 4.6.3-ls201 (2026-07-16)

Upstream image rebuild (`glitch-v4.6.3-ls340` → `4.6.3-ls201`) — packaging / base-image refresh, no application changes (Mastodon **4.6.3**).

## glitch-v4.6.3-ls340 (2026-07-15)

Upstream image rebuild (`4.6.3-ls200` → `glitch-v4.6.3-ls340`) — packaging / base-image refresh, no application changes (Mastodon **4.6.3**).

## 4.6.3-ls200 (2026-07-04)

Updated to upstream Mastodon **4.6.3** (image `4.6.3-ls200`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Update dependencies

### Added

- Add “Update available” navigation item at top of navbar when new Mastodon versions are available (#39705 by @ClearlyClaire)
- Add rendering of post images in emails (#39636 by @diondiondion)

### Fixed

- Fix “view collection” menu item appearing on collection page (#39694 by @mkljczk)
- Fix incorrect filter cache key sometimes causing incorrect filters to be applied (#39698 by @ClearlyClaire)
- Fix missing `to_json` to publish announcement reaction worker (#39685 by @mjankowski)
- Fix duplicate "clear" button shown in main search input in Chrome (#39679 by @diondiondion)
- Fix visual glitch with the spoiler button (#39677 by @ChaosExAnima)
- Fix invisible username during post highlight animation (#39659 by @diondiondion)
- Fix follow button floating on profiles when overview landing page is enabled (#39650 by @FFederi)
- Fix encryption warning "read more" link (#39635 by @thomas-pike)
- Fix `tootctl media lookup` failing on some setups (#39615 by @brookmiles)
- Fix visible transparent navigation link borders in Windows forced-contrast mode (#39614 by @diondiondion)
- Fix crash with some browser extensions injecting custom elements in the page (#39507 by @OriginalRoOhi)

### Upgrade notes

To get the code for v4.6.3, use `git fetch && git checkout v4.6.3`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.6.2.


If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.6.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.3)

## 4.6.2-ls199 (2026-07-03)

Upstream image rebuild (`4.6.2-ls198` → `4.6.2-ls199`) — packaging / base-image refresh, no application changes (Mastodon **4.6.2**).

## 4.6.2-ls198 (2026-06-26)

Updated to upstream Mastodon **4.6.2** (image `4.6.2-ls198`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

This release is made solely to update FFmpeg in our docker container images to fix [CVE-2026-8461](https://github.com/advisories/GHSA-qff7-4q6c-m8h6) (critical severity). It is critical to update if you use our docker container images.

If you are not using our docker container images, please make sure your system FFmpeg is updated to a fixed version, that is, 8.1.2, 7.1.5, 6.1.6, or 5.1.10.

For the recently released v4.6.1, see  [4.6.1 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.1) for information.

### Changelog

### Security

- Update FFMpeg version used in the container image to fix [CVE-2026-8461](https://github.com/advisories/GHSA-qff7-4q6c-m8h6) (critical severity)

### Upgrade notes

To get the code for v4.6.2, use `git fetch && git checkout v4.6.2`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### Update steps

The following instructions are for updating from 4.6.1.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.6.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0).

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.2)

## 4.6.1-ls198 (2026-06-25)

Updated to upstream Mastodon **4.6.1** (image `4.6.1-ls198`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

This is a patch release for 4.6.

Check out the [4.6.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0) for information.

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Update dependencies

### Added

- Add `avatar_description` and `header_description` to `/api/v1/accounts/update_credentials` (#39547 and #39574 by @ClearlyClaire and @mkljczk)
  - This is available starting from Mastodon API version `11` and intended to provide an easier implementation path for clients implementing a similar feature in forks.
  - The new `/api/v1/profile` API remains the recommended API for setting avatar and header description as well as other profile values.

### Fixed

- Fix combobox menu not closing after a selection (#39595 by @diondiondion)
- Fix Emoji IndexedDB upgrades when multiple tabs are open (#39576 by @ChaosExAnima)
- Fix combobox listbox not scrolling up when new suggestions have loaded (#39588 by @diondiondion)
- Fix media modal navigation in RTL languages (#39587 by @diondiondion)
- Fix accounts not visible in collection editor in advanced web interface (#39586 by @diondiondion)
- Fix error on login with certain LDAP configurations (#39571 by @oneiros)
- Fix simplified layout applying to other pages in web UI (#39570 by @Gargron)
- Fix emoji database loading in web worker (#39558 and #39562 by @ChaosExAnima)
- Fix display name length limit being incorrectly enforced in web UI (#39499 by @shleeable)
- Fix advanced UI columns not using mobile styles (#39528 by @diondiondion)
- Fix "private mention" post heading overlapping thread line (#39521 and #39554 by @diondiondion)
- Fix misattribution of remote featured collections in some cases (#39523, #39525, and #39550 by @oneiros)
- Fix custom profile field overflow (#39513 by @diondiondion)
- Fix fetching unknown key when it's not the actor's first, and add error handling for unavailable keys (#39512 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.6.1, use `git fetch && git checkout v4.6.1`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.6.0.

- Ruby: 3.3 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 22 or newer
- libvips: 8.13 or newer
- FFMpeg: 5.1 or newer

### ImageMagick removal and libvips replacement

ImageMagick has been deprecated since Mastodon 4.4.0 and is now unsupported. If you used `MASTODON_USE_LIBVIPS=false`, this will be ignored and you will need to install `libvips`.

### Theming system changes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.1)

## 4.6.0-ls197 (2026-06-18)

Updated to upstream Mastodon **4.6.0** (image `4.6.0-ls197`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

For a user-focused highlight of these changes, see https://blog.joinmastodon.org/2026/06/mastodon-4.6/
For changes of particular interest to application developers, see https://blog.joinmastodon.org/2026/06/mastodon-4-6-for-devs/
For a more detailed run-down on the changes, see the Changelog section below!

### Upgrade overview

> [!TIP]
> A [hotfix release](https://github.com/mastodon/mastodon/releases/tag/v4.6.1) is available for this branch, please update directly to it or a later version, while following the instructions below.

This release contains upgrade notes that deviate from the norm:

:warning: The minimum supported version for Ruby has been bumped to 3.3\
:warning: The minimum supported version for Node.JS has been bumped to 22\
:warning: The minimum supported version for FFMpeg has been bumped to 5.1\
:warning: ImageMagick support has been dropped, libvips is required\
:warning: Custom themes need to be updated\
ℹ️ Requires assets recompilation\
ℹ️ Requires streaming server restart\
ℹ️ Requires database migrations

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Added

- **Add collections** (#37992, #37005, #37049, #37020, #37053, #37110, #37117, #37122, #37154, #37157, #37176, #37192, #37222, #37225, #37254, #37277, #37298, #37322, #37434, #37468, #37514, #37512, #37549, #37556, #37560, #37580, #37591, #37552, #37618, #37643, #37658, #37731, #37678, #37741, #37762, #37790, #37805, #37823, #37837, #37842, #37850, #37848, #37812, #37950, #37898, #37916, #37920, #37927, #37928, #37961, #37967, #37974, #37989, #37986, #38004, #38026, #38027, #38030, #38038, #38065, #38081, #38082, #38096, #38106, #38113, #38124, #38133, #38144, #38153, #38166, #38167, #38169, #38170, #38177, #38193, #38213, #38251, #38255, #38256, #38282, #38298, #38292, #38307, #38306, #38316, #38115, #38329, #38334, #38337, #38351, #38368, #38370, #38356, #38383, #38386, #38385, #38394, #38393, #38399, #38402, #38409, #38414, #38413, #38424, #38425, #38450, #38508, #38528, #38534, #38536, #38540, #38543, #38491, #38586, #38611, #38588, #38612, #38628, #38626, #38630, #38633, #38629, #38638, #38645, #38644, #38636, #38660, #38657, #38688, #38690, #38672, #38698, #38697, #38708, #38712, #38713, #38709, #38719, #38728, #38730, #38732, #38739, #38749, #38751, #38750, #38767, #38769, #38783, #38785, #38959, #38786, #38794, #38776, #38817, #38792, #38822, #38827, #38831, #38830, #38844, #38843, #38852, #38850, #38847, #38865, #38897, #38900, #38919, #38933, #38934, #38935, #38942, #38941, #38954, #38961, #38957, #38962, #38991, #39009, #39062, #39029, #39069, #39020, #39073, #39082, #39096, #39080, #39182, #39143, #39127, #37929, #38029, #39194, #39198, #39210, #39211, #39202, #39214, #39215, #39220, #39234, #39260, #39251, #39361, #39357, #39349, #39287, #39376, #39289, #39342, #38711, #39379, #39282, #39286, #39296, #39047, #39346, #39373, #39372, #39429, and #39457 by @ChaosExAnima, @ClearlyClaire, @Gargron, @arte7, @diondiondion, @mjankowski, @oneiros, and @shleeable)

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.6.0)

## 4.5.11-ls196 (2026-06-12)

Upstream image rebuild (`4.5.11-ls195` → `4.5.11-ls196`) — packaging / base-image refresh, no application changes (Mastodon **4.5.11**).

## 4.5.11-ls195 (2026-06-04)

Updated to upstream Mastodon **4.5.11** (image `4.5.11-ls195`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Changelog

### Security

- Fix allowed attribution domains spoofing ([GHSA-rwcw-vq68-g34p](https://github.com/mastodon/mastodon/security/advisories/GHSA-rwcw-vq68-g34p))
- Fix uncaught exception in message sanitization causing Denial of Service ([GHSA-qrgq-9fx2-vf2r](https://github.com/mastodon/mastodon/security/advisories/GHSA-qrgq-9fx2-vf2r))
- Update dependencies

### Fixed

- Fix remote statuses with large media descriptions being rejected (#39135 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.5.11, use `git fetch && git checkout v4.5.11`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.5.0.

- Ruby: 3.2 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 20.19 or newer
- libvips (optional, instead of ImageMagick): 8.13 or newer
- ImageMagick (optional if using libvips): 6.9.7-7 or newer

### Update steps

The following instructions are for updating from 4.5.10.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.5.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install`
2. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.11)

## 4.5.10-ls194 (2026-05-29)

Upstream image rebuild (`4.5.10-ls193` → `4.5.10-ls194`) — packaging / base-image refresh, no application changes (Mastodon **4.5.10**).

## 4.5.10-ls193 (2026-05-24)

Updated to upstream Mastodon **4.5.10** (image `4.5.10-ls193`):

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Fix SSRF protection bypass ([GHSA-crr4-7rm4-8gpw](https://github.com/mastodon/mastodon/security/advisories/GHSA-crr4-7rm4-8gpw), [GHSA-xx55-4rrg-8xg6](https://github.com/mastodon/mastodon/security/advisories/GHSA-xx55-4rrg-8xg6))
- Fix Linked-Data Signature bypass through JSON-LD graph restructuring features ([GHSA-53m7-2wrh-q839](https://github.com/mastodon/mastodon/security/advisories/GHSA-53m7-2wrh-q839), [GHSA-chgx-jx3p-rf73](https://github.com/mastodon/mastodon/security/advisories/GHSA-chgx-jx3p-rf73))
- Updated dependencies

### Fixed

- Fix type of `interactingObject`, `interactionTarget` and add missing `QuoteAuthorization` (#38940 by @ClearlyClaire)

### Removed

- Remove unused devise strategies (#38795 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.5.10, use `git fetch && git checkout v4.5.10`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.5.0.

- Ruby: 3.2 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 20.19 or newer
- libvips (optional, instead of ImageMagick): 8.13 or newer
- ImageMagick (optional if using libvips): 6.9.7-7 or newer

### Update steps

The following instructions are for updating from 4.5.9.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.5.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.10)

## 4.5.9-ls192 (2026-05-19)

Upstream image rebuild (`4.5.9-ls191` → `4.5.9-ls192`) — packaging / base-image refresh, no application changes (Mastodon **4.5.9**).

## 4.5.9-ls191 (2026-05-12)

Upstream image rebuild (`4.5.9` → `4.5.9-ls191`) — packaging / base-image refresh, no application changes (Mastodon **4.5.9**).

## 4.5.9 (02-05-2026)

- Initial release based on linuxserver/docker-mastodon v4.5.9
- HA ingress support via nginx HTTP (port 80)
- Auto-generation and persistence of SECRET_KEY_BASE, OTP_SECRET, VAPID keys, and Active Record encryption keys
- External PostgreSQL and Redis required
- SMTP email configuration
- HTTPS nginx redirect disabled for ingress compatibility
- Elasticsearch support optional (ES_ENABLED toggle)
- Port 443 exposed for direct/federation access

### Upstream Mastodon 4.5.9

<h1><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./lib/assets/wordmark.dark.png?raw=true">
  <source media="(prefers-color-scheme: light)" srcset="./lib/assets/wordmark.light.png?raw=true">
  <img alt="Mastodon" src="./lib/assets/wordmark.light.png?raw=true" height="34">
</picture></h1>

### Upgrade overview

This release contains upgrade notes that deviate from the norm:

ℹ️ Requires assets recompilation

For more information, view the complete release notes and scroll down to the upgrade instructions section.

### Changelog

### Security

- Insufficient verification of email addresses ([GHSA-5r37-qpwq-2jhh](https://github.com/mastodon/mastodon/security/advisories/GHSA-5r37-qpwq-2jhh))
- Updated dependencies

### Added

- Add trademark warning to `mastodon:setup` task (#38548 by @ClearlyClaire)

### Fixed

- Fix definition for `quote` in JSON-LD context (#38686 by @ClearlyClaire)
- Fix being unable to disable sound for quote update notification (#38537 by @ClearlyClaire)
- Fix being able to quote someone you blocked (#38608 by @ClearlyClaire)

### Upgrade notes

To get the code for v4.5.9, use `git fetch && git checkout v4.5.9`.

> [!NOTE]
> As always, make sure you have backups of the database before performing any upgrades. If you are using docker-compose, this is how a backup command might look: `docker exec mastodon_db_1 pg_dump -Fc -U postgres postgres > name_of_the_backup.dump`

### Dependencies

External dependencies have not changed since v4.5.0.

- Ruby: 3.2 or newer
- PostgreSQL: 14 or newer
- Elasticsearch (recommended, for full-text search): 7.x (OpenSearch should also work)
- LibreTranslate (optional, for translations): 1.3.3 or newer
- Redis: 7.0 or newer
- Node: 20.19 or newer
- libvips (optional, instead of ImageMagick): 8.13 or newer
- ImageMagick (optional if using libvips): 6.9.7-7 or newer

### Update steps

The following instructions are for updating from 4.5.8.

If you are upgrading directly from an earlier release, please carefully read the upgrade notes for the skipped releases as well, as they often require extra steps such as database migrations. In particular, it is very important to read the [4.5.0 release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.0).

### Non-Docker

> [!TIP]
> The `charlock_holmes` gem may fail to build on some systems with recent versions of gcc.
If you run into this issue, try `BUNDLE_BUILD__CHARLOCK_HOLMES="--with-cxxflags=-std=c++17" bundle install`.

1. Install dependencies with `bundle install` and `yarn install --immutable`
2. Precompile the assets: `RAILS_ENV=production bundle exec rails assets:precompile`
3. Restart all Mastodon processes.

### When using Docker

1. Restart all Mastodon processes.

[Full release notes](https://github.com/mastodon/mastodon/releases/tag/v4.5.9)
