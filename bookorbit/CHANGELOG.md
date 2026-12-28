<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 3.14.0 (2026-12-28)

Updated to upstream BookOrbit **3.14.0**:

### Highlights

- **Discover books beyond your library**: Suggestions of books you do not own yet, from Audible and, when an admin turns it on, Goodreads. Find them on book pages, a dashboard shelf and a Discover page, seed them from a book, collection or Smart Scope, and request one without leaving the page. On the web and in iOS 1.16.0, for people given the Discover permission. <!-- icon: Compass -->

<p>
<img width="812" alt="The Discover page with suggestions for you" src="https://github.com/user-attachments/assets/beccc44c-5776-4e61-a019-c976c5fa673b" />
</p>

<p>
<img width="812" alt="The Beyond your library shelf on the dashboard" src="https://github.com/user-attachments/assets/013729a8-0174-4e10-b1cd-21d974bc1ab0" />
</p>

<p>
<img align="top" width="236" alt="Requesting a suggested book without leaving the page" src="https://github.com/user-attachments/assets/f6fb70b2-d116-46b8-b310-935bafdf2850" />
<img align="top" width="200" alt="Discover in the iPhone app" src="https://github.com/user-attachments/assets/74880c3a-7eec-4268-9fa6-375dbd2b1ee0" />
</p>

<hr>

- **A Timeline of everything you read**: Every reading day on one page, with a calendar to jump by, filters and an export. Sessions can be edited, moved or deleted, synced ones included, and on the web two attempts at a book can be merged into one. On the web and in iOS 1.16.0, which also has a new Reading Log. <!-- icon: CalendarClock -->

<p>
<img width="812" alt="The Timeline with reading days and a calendar" src="https://github.com/user-attachments/assets/be1005e6-2931-4155-a4d6-ac8b64bc5f36" />
</p>

<p>
<img align="top" width="405" alt="Editing a reading session" src="https://github.com/user-attachments/assets/97e90c71-f2b6-4b21-8011-74a09e6f14bc" />
<img align="top" width="195" alt="The Timeline in the iPhone app" src="https://github.com/user-attachments/assets/29dc0d66-939f-4e20-88a1-6bb1742785dd" />
<img align="top" width="195" alt="A book's Reading Log as day cards" src="https://github.com/user-attachments/assets/f2a6d86a-fa0f-4a8e-a065-03d7d8795657" />
</p>

<hr>

- **An audiobook player that stays with you**: The web player now keeps playing from page to page, comes back paused after a reload and answers the system's media controls. One now-playing bar carries audiobooks, text-to-speech and read-along, and speeds go up to 4x. Up Next is now kept on the server and shared with iOS 1.16.0. <!-- icon: AudioLines -->

<p>
<img width="812" alt="The now-playing bar on a library page" src="https://github.com/user-attachments/assets/054ab507-fdfb-463e-95b4-7811f1d0e38e" />
</p>

<p>
<img width="386" alt="Up Next kept on the server" src="https://github.com/user-attachments/assets/2f7e0afd-2056-418f-adfe-375bed7d17b3" />
</p>

<hr>

- **Ask for a narrator on audiobook requests**: An audiobook request can now name a narrator. Automatic downloads then take only a release that names them, and otherwise the request waits for a pick by hand. On the web and in iOS 1.16.0. <!-- icon: Mic -->

<p>
<img width="812" alt="An audiobook request with a narrator asked for" src="https://github.com/user-attachments/assets/e6f590f9-38b0-446c-a10d-bfbca5354f93" />
</p>

<p>
<img width="200" alt="Asking for a narrator in the iPhone app" src="https://github.com/user-attachments/assets/1e9cc4c1-785f-4b83-aa95-1d00274b3ab9" />
</p>

<hr>

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/bookorbit/bookorbit/releases/tag/v3.14.0)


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
