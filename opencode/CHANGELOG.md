<!-- markdownlint-disable -->
<!-- Changelog entries mirror upstream release notes verbatim; upstream formatting is intentionally preserved, so style rules are disabled for this file. -->

## 2.7.0 (2026-12-29)

Updated to upstream OpenCode **2.7.0**:

### Highlights

- **Call OpenCode from Code Mode**: Scripts can now call allowlisted OpenCode API routes with `fetch("opencode:///api/...")`, controlled by the new `opencode_api` permission. ([#76688](https://github.com/anomalyco/opencode/pull/76688), [#76081](https://github.com/anomalyco/opencode/pull/76081), [#77067](https://github.com/anomalyco/opencode/pull/77067), [#77072](https://github.com/anomalyco/opencode/pull/77072))
- **Web fetching moves into Code Mode**: Replaced the standalone `webfetch` tool with `fetch()` inside Code Mode, still gated by the `webfetch` permission, and enabled `execute` on `explore` by default. ([#75741](https://github.com/anomalyco/opencode/pull/75741), [#75480](https://github.com/anomalyco/opencode/pull/75480), [#77063](https://github.com/anomalyco/opencode/pull/77063))
- **Subagents and background jobs stay in sync**: Subagents now wait for their background work before reporting, `persistent: true` keeps servers running, and compaction checkpoints retain subagents and active jobs. ([#75744](https://github.com/anomalyco/opencode/pull/75744), [#75467](https://github.com/anomalyco/opencode/pull/75467))
- **Cleaner Markdown tables on Desktop**: Tables now use balanced column sizing, break out of narrow prose columns with soft edge fades, and reflow live as you resize panes. ([#75195](https://github.com/anomalyco/opencode/pull/75195), [#76767](https://github.com/anomalyco/opencode/pull/76767), [#77029](https://github.com/anomalyco/opencode/pull/77029))

### Upgrade notes

- **Removed `webfetch` tool**: Web fetching now goes through Code Mode `fetch`, still gated by the `webfetch` permission. Built-in `explore` now allows `execute` by default; custom agents that deny `execute` need to allow it to fetch URLs directly. ([#75741](https://github.com/anomalyco/opencode/pull/75741), [#77063](https://github.com/anomalyco/opencode/pull/77063))
- **New `opencode_api` permission**: `opencode://` requests use `opencode_api` (for example `POST /api/session`) instead of `shell` rules for `opencode api`. The built-in `plan` agent denies `opencode_api` by default, requests targeting other directories check `external_directory`, and saved approvals match the specific route pattern. Add an `opencode_api` rule if you restrict `shell` or run locked-down custom agents. ([#76081](https://github.com/anomalyco/opencode/pull/76081), [#76688](https://github.com/anomalyco/opencode/pull/76688), [#77067](https://github.com/anomalyco/opencode/pull/77067), [#77072](https://github.com/anomalyco/opencode/pull/77072))
- **Graduated and removed flags**: `subagent_join`, `codemode_shell_timeout`, `opencode_api`, `compaction_jobs`, and `litellm_gateways` are now always on, and `no_project` was replaced by the experimental Desktop Home folder setting. Leftover `experimental.<flag>` entries in config are ignored, so `false` opt-outs no longer apply. ([#75744](https://github.com/anomalyco/opencode/pull/75744), [#75726](https://github.com/anomalyco/opencode/pull/75726), [#75467](https://github.com/anomalyco/opencode/pull/75467), [#75096](https://github.com/anomalyco/opencode/pull/75096), [#75716](https://github.com/anomalyco/opencode/pull/75716))

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)


## 2.6.7.5 (2026-12-23)

- Runtime HA integration moved into the shared `ha_common.sh` module (`ha::apply_tz`, `ha::env_vars`, `ha::secret`, `ha::require`, `ha::export_options`; option export is loaded from `/run/ha.env` instead of rewriting scripts); the duplicated per-script blocks were removed.

## 2.6.7.4 (2026-12-23)

- Build: take the upstream release version from `BUILD_UPSTREAM_VERSION` (the updater's `upstream_version`) instead of stripping the local build suffix in the Dockerfile.

## 2.6.7.3 (2026-12-23)

- Migrate to the Supervisor 2026.07 app-based mapping names (`app_config` / `all_app_configs` / `local_apps`) and pin `homeassistant: 2026.7.0`.

## 2.6.7.2 (2026-12-23)

- Build: shared `.templates/` scripts are copied via the named `templates` build context (`COPY --from=templates`) — no image content change.

## 2.6.7.1 (2026-12-23)

- Fix the server never starting on opencode 2.x: `opencode web --hostname/--port` no longer exists; start `opencode serve` (v2 API and web server) instead.

## 2.6.7 (2026-12-23)

Updated to upstream OpenCode **2.6.7**:

### Highlights

- **Persistent mode on more models**: The `Persistent` variant is now available on Responses API models that support it, keeping the agent working through a task to a verified result. ([#74258](https://github.com/anomalyco/opencode/pull/74258))
- **Export sessions as Markdown**: Export full transcripts as Markdown or JSON from the `Export` menu or command palette on Desktop and OpenCode Web. ([#74448](https://github.com/anomalyco/opencode/pull/74448))
- **Inline HTML previews**: Preview local HTML files right inside `Files` instead of leaving the panel, with live CSS, JS, assets, and links on Desktop. ([#72714](https://github.com/anomalyco/opencode/pull/72714))
- **Screen-reader mode**: Choose `Auto`, `On`, or `Off` under `Settings → Appearance → Screen reader` for native browse mode and thinking or stopping cues. ([#74793](https://github.com/anomalyco/opencode/pull/74793), [#74804](https://github.com/anomalyco/opencode/pull/74804))

### Core

#### Improvements

- Offer `Persistent` on Responses API models declaring `disabled` effort, with per-API effort lists and no subagent inheritance. ([#74258](https://github.com/anomalyco/opencode/pull/74258))
- Support Azure OpenAI and Google Vertex AI in `decision()` and `decisions` using existing auth. ([#74378](https://github.com/anomalyco/opencode/pull/74378))
- Graduate OpenID Connect sign-in status in `/connect` and Desktop out of `experimental.identity_status`. ([#74415](https://github.com/anomalyco/opencode/pull/74415))
- Enrich built-in LiteLLM models from `models.dev` (keeping overrides), and add opt-in separate sign-ins and catalogs for named gateways (`experimental.litellm_gateways`). Thanks [@alilxxey](https://github.com/alilxxey). ([#71623](https://github.com/anomalyco/opencode/pull/71623), [#74424](https://github.com/anomalyco/opencode/pull/74424))
- Raise the Code Mode `tools.shell` output cap to 1 MiB and remove its line cap. ([#74292](https://github.com/anomalyco/opencode/pull/74292))
- Add `"titles"` and `"updates"` to Claude `thinking.display` on Anthropic Messages and Bedrock Converse. ([#74847](https://github.com/anomalyco/opencode/pull/74847))
- Refresh bundled `models.dev` catalogs (Anthropic, OpenCode, and built-in snapshot). ([#75028](https://github.com/anomalyco/opencode/pull/75028))
- Remove the opt-in `env_secrets` (including `Settings → Secrets`, `/secret`, and stored values on upgrade), `idle_compaction`, and `wait` experiments. ([#74135](https://github.com/anomalyco/opencode/pull/74135), [#74413](https://github.com/anomalyco/opencode/pull/74413), [#74716](https://github.com/anomalyco/opencode/pull/74716), [#74736](https://github.com/anomalyco/opencode/pull/74736))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.6.7)


## 2.6.6.1 (2026-12-21)

- Fix startup crash when the `env_vars` option was set (or empty): the environment variable loop aborted the startup script before the server started.
- Add `translations/en.yaml` (readable option labels in the Configuration tab).
- Fix broken `org.opencontainers.image.documentation` link (`blob/master`).

## 2.6.6 (2026-12-20)

Updated to upstream OpenCode **2.6.6**:

### Highlights

- **GUI plugins on Web and remote servers**: Experimental GUI plugins now work in OpenCode Web and with remote servers in Desktop, isolated per server while your host server's plugins stay loaded. ([#73679](https://github.com/anomalyco/opencode/pull/73679), [#73713](https://github.com/anomalyco/opencode/pull/73713))
- **Refined sidebar headers and grouping**: Collapsible **Pinned** and **Projects** headers, indented rows with a subtle guide rail, cleaner headers without inline chevrons, and **Show on row** shortened to **Show**. ([#73717](https://github.com/anomalyco/opencode/pull/73717))
- **Infinite scroll in the Media panel**: Browse large sessions in one continuous list instead of clicking Newer and Older. Pages load as you scroll and stay cached when you scroll back up. ([#73639](https://github.com/anomalyco/opencode/pull/73639))

### Core

#### Improvements

- Add optional `include=files` and conditional `revision` query parameters to `GET /api/plugin/gui` (plus `files` and `filesError` fields and updated `@opencode/client` bindings) so remote and Web clients fetch GUI plugin bundles once with extension, symlink, and size checks (512 files / 2 MiB per file / 16 MiB total) and skip re-downloading unchanged bundles. ([#73679](https://github.com/anomalyco/opencode/pull/73679))

### Desktop

#### Improvements

- Run third-party experimental GUI plugins in OpenCode Web and against remote `opencode serve` instances in Desktop, scoping discovery, secrets, live refreshes, and reconnect resyncs to each server while keeping your host server's plugins loaded across server switches, preserving `local` access for host-server plugins, and filtering **Settings → Extensions → Plugins** to the selected server. ([#73679](https://github.com/anomalyco/opencode/pull/73679), [#73713](https://github.com/anomalyco/opencode/pull/73713))
- Replace the **Media** panel's 24-item **Newer** / **Older** pagination with infinite scroll and windowed thumbnails, loading 48 files at a time and keeping loaded pages cached as you scroll back up. ([#73639](https://github.com/anomalyco/opencode/pull/73639))
- Refine sidebar section headers and project grouping: add collapsible **Pinned** and **Projects** headers, indent rows with a subtle vertical guide rail under grouped headers, remove inline chevrons and project-badge dimming, match header height and spacing to session rows so toggling grouping does not jump, restore hover highlights, move **List options** onto the first automatic section header in **Recent** sort instead of a permanent **Sessions** header, and rename **Show on row** to **Show**. ([#73717](https://github.com/anomalyco/opencode/pull/73717))
- Enable SVG `<text>` rendering inside the desktop image cache with pre-validated default fonts. ([#73632](https://github.com/anomalyco/opencode/pull/73632))

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.6.6)


## 2.6.4 (2026-12-19)

Updated to upstream OpenCode **2.6.4**:

### Highlights

- **Sessions sidebar is back and consolidated**: Set it up your way: stick with top Tabs, or flip to the sidebar for a clean, ungrouped list of open tabs in your own order (or all recent sessions). Want more structure? Group open tabs by project, add shared sections, or group Recent by status (Unread, Running, Recent) with Hide — all optional. ([#72596](https://github.com/anomalyco/opencode/pull/72596))
- **Broader browser support on Web**: OpenCode Web now works on Safari and iOS 17.4+, Firefox 112+, and Chrome/Edge 114+, bringing the web app to more desktop and mobile browsers. The unsupported-browser notice is also localized across all 62 locales. ([#72249](https://github.com/anomalyco/opencode/pull/72249), [#72396](https://github.com/anomalyco/opencode/pull/72396))
- **Unified model picker by default**: Desktop now opens Favorites, Recent, and the model catalog together by default, retiring the experimental Model favorites toggle while preserving your saved favorites and order. Rows show effort beside the model, hover reveals clipped labels and offer expiry dates, and Free appears once. ([#72366](https://github.com/anomalyco/opencode/pull/72366), [#72372](https://github.com/anomalyco/opencode/pull/72372))
- **Expanded GUI plugin SDK**: Desktop expands its experimental GUI plugin SDK with zero-build TypeScript and JSX, new slots and menus, `ui.canvas`, `ui.chart`, six new widgets, and WGSL shaders and color filters. Also adds cross-plugin registries, confined 64 MiB storage, and scoped command permissions. ([#72499](https://github.com/anomalyco/opencode/pull/72499))
- **Performance and reliability fixes**: Faster rendering and networking, plus fixes for web drafts, terminals, WSL paths, lexer hangs, and accessibility. ([#72509](https://github.com/anomalyco/opencode/pull/72509), [#72717](https://github.com/anomalyco/opencode/pull/72717), [#72420](https://github.com/anomalyco/opencode/pull/72420), [#72359](https://github.com/anomalyco/opencode/pull/72359), [#72624](https://github.com/anomalyco/opencode/pull/72624), [#72350](https://github.com/anomalyco/opencode/pull/72350), [#72429](https://github.com/anomalyco/opencode/pull/72429))

### Core

#### Improvements

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.6.4)


## 2.6.3 (2026-12-18)

Updated to upstream OpenCode **2.6.3**:

### Highlights

- **Home is back**: Home returns to the Desktop sidebar and titlebar, listing every project's sessions by day, grouped by server, with `Alt+Home` / `Cmd+B` to open it. Settings now lives on Home instead of the sidebar and titlebar. ([#72242](https://github.com/anomalyco/opencode/pull/72242))
- **Web UI auth and crash fixes**: Send same-origin credentials for reverse-proxy auth, guard startup Wasm warm-up, and fix a Firefox subagent crash. ([#72181](https://github.com/anomalyco/opencode/pull/72181), [#72165](https://github.com/anomalyco/opencode/pull/72165), [#72160](https://github.com/anomalyco/opencode/pull/72160))
- **Wayland and Linux browser fixes**: Remember Wayland window size, maximized, and fullscreen state, and start the browser engine under `umask 0002`. ([#72136](https://github.com/anomalyco/opencode/pull/72136), [#72201](https://github.com/anomalyco/opencode/pull/72201))
- **macOS accents and custom themes**: Restore the macOS press-and-hold accent picker and load custom desktop theme JSON files from config folders. ([#72227](https://github.com/anomalyco/opencode/pull/72227), [#72167](https://github.com/anomalyco/opencode/pull/72167))
- **Taskbar badge and browser dialogs**: Exclude archived sessions from unread badges and fix delayed typing in browser Basic Auth and JS prompts. ([#72139](https://github.com/anomalyco/opencode/pull/72139), [#72200](https://github.com/anomalyco/opencode/pull/72200), [#72212](https://github.com/anomalyco/opencode/pull/72212), [#72186](https://github.com/anomalyco/opencode/pull/72186))
- **MCP Apps restored**: Re-enable experimental **MCP Apps** support in Desktop. ([#72076](https://github.com/anomalyco/opencode/pull/72076))

### Core

#### Bug fixes

- Stop `claude-agent` sessions from writing to Claude Code's scratchpad under `/var/tmp`, and give them OpenCode's temp directory guidance. ([#72317](https://github.com/anomalyco/opencode/pull/72317))
- Keep late MCP responses from surfacing as disconnect errors. ([#72293](https://github.com/anomalyco/opencode/pull/72293))
- Use the configured `shell` for persistent terminals opened from Desktop instead of always falling back to `$SHELL`. ([#72231](https://github.com/anomalyco/opencode/pull/72231))
- Clarify the `watch` tool description: re-watching the same target updates the existing watch, and `unattended` applies to it immediately. ([#72000](https://github.com/anomalyco/opencode/pull/72000))
- Keep the `/goal` reminder prompt prefix stable after compaction to preserve prompt caching. ([#72057](https://github.com/anomalyco/opencode/pull/72057))
- Skip unnecessary git snapshots on metadata-only revert stages, removing a 1–1.4 s delay when stopping an unanswered prompt. ([#72170](https://github.com/anomalyco/opencode/pull/72170))

### TUI

#### Improvements

- Add `Ctrl+Shift+P` and `Super+K` as secondary shortcuts for the command palette. ([#72194](https://github.com/anomalyco/opencode/pull/72194))
- Bind `Super+Alt+[` and `Super+Alt+]` to step between user messages. ([#72197](https://github.com/anomalyco/opencode/pull/72197))

### Desktop

#### Improvements

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.6.3)


## 2.6.0 (2026-12-17)

Updated to upstream OpenCode **2.6.0**:

### Highlights

- **Goodbye Electron: Native Desktop and Web on Rune**: Up to 100× faster, as low as 40 MB CPU / 90 MB GPU in Windows Task Manager, and up to 40% smaller installers. We ditched Electron for Rust on Rune with fluid motion, zero Chromium at launch, automatic v2.5.1 migration, and the same app in your browser. ([#70567](https://github.com/anomalyco/opencode/pull/70567), [#70593](https://github.com/anomalyco/opencode/pull/70593))
- **Experimental Psychoscript GUI Plugins**: Extend OpenCode Desktop with zero-build plain JavaScript (`.js`) plugins and a `plugin.toml` manifest, using the same contract our built-in browser, terminal, and review plugins run on. Install with `opencode plugin add`, approve permissions, and live-reload with `--plugin-hot`. ([#70596](https://github.com/anomalyco/opencode/pull/70596), [#70624](https://github.com/anomalyco/opencode/pull/70624))
- **Automations Workbench and Live Edits**: Manage automations in a full-width workbench showing full scripts and arguments inline, and inspect a session's automations inside the **Details** side panel. Edit automations in place without losing history or state, and set an optional `timeout` now that the 30-second code cap is gone. ([#70829](https://github.com/anomalyco/opencode/pull/70829), [#69833](https://github.com/anomalyco/opencode/pull/69833), [#69595](https://github.com/anomalyco/opencode/pull/69595))
- **Auto-Compaction Matches Official Providers**: Long sessions now compact before they grow slow and expensive. 1M-context Claude models auto-compact near 367k tokens (matching Anthropic's default instead of 850k), and direct OpenAI API keys cap GPT-6.1+ Sol and Terra at Codex's 500k window. Opt out anytime in config. ([#69198](https://github.com/anomalyco/opencode/pull/69198), [#70839](https://github.com/anomalyco/opencode/pull/70839))
- **Two Levels of Subagents by Default**: Subagents can now delegate to their own subagents out of the box, with default nesting raised from 1 to 2 and `general` allowed to spawn child subagents. Local sessions can also create and message other sessions directly without enabling a flag. ([#70264](https://github.com/anomalyco/opencode/pull/70264), [#71503](https://github.com/anomalyco/opencode/pull/71503))
- **Reworked Sidebar and Navigation**: Top tabs remain the default, and a streamlined **Navigation** layout now replaces the legacy sidebar and Inbox view. Switch between **Tabs** (Top or Side) and the new **Sidebar** list (**Pinned** and **Recent**) under **Settings → Preferences** (**Layout** and **Tab position**). ([#71934](https://github.com/anomalyco/opencode/pull/71934), [#71992](https://github.com/anomalyco/opencode/pull/71992))
- **Tab Tear-Out and Reopen Closed Windows**: In **Tabs** mode, pull any tab off the strip into its own window or drop it into another window. Restore closed windows from the Undo toast, and reopen closed draft tabs (with attachments) for up to 7 days with `Cmd/Ctrl+Shift+T`. ([#70567](https://github.com/anomalyco/opencode/pull/70567))

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.6.0)


## process-daemon-v0.6.1 (2026-12-12)

Updated to upstream OpenCode **process-daemon-v0.6.1**:

opencode-pty 0.6.1 (protocol 9) from packages/process-daemon, published to npm as @opencode/pty@0.6.1.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/process-daemon-v0.6.1)


## 2.5.1 (2026-12-10)

Updated to upstream OpenCode **2.5.1**:

### Highlights

- **Faster desktop tab strip**: The titlebar tab strip no longer does work per tab for every other tab, so windows with many open tabs stay responsive. ([#69411](https://github.com/anomalyco/opencode/pull/69411))
- **Model picker follows other clients**: The composer's model and agent pickers update when another client changes the session's model or agent. ([#69482](https://github.com/anomalyco/opencode/pull/69482))

### Core

#### Improvements

- Report Claude Agent plan limits as quota errors with their reset time instead of retrying them. ([#69369](https://github.com/anomalyco/opencode/pull/69369))
- Keep MCP Apps `ui://` resources out of the model's resource list. ([#69443](https://github.com/anomalyco/opencode/pull/69443))

#### Bug fixes

- Finish OpenAI structured refusals as a content-filter result, so a refused step shows "Provider blocked the response" instead of ending as normal text. ([#69281](https://github.com/anomalyco/opencode/pull/69281))
- Record interrupted Code Mode sub-calls separately from errors, and repair top-level calls against Code Mode's input schema. ([#68000](https://github.com/anomalyco/opencode/pull/68000), [#69414](https://github.com/anomalyco/opencode/pull/69414))
- Retry the blob hash migration on the next start after a temporary file read error instead of dropping the file. ([#69195](https://github.com/anomalyco/opencode/pull/69195))
- Only send a string `provider` setting to OpenAI-compatible hosts. ([#69248](https://github.com/anomalyco/opencode/pull/69248))
- Fail cleanly on Windows when a `.cmd` or `.bat` command gets an argument with a line break (cross-spawn 7.1.2). ([#68515](https://github.com/anomalyco/opencode/pull/68515))

### TUI

#### Bug fixes

- Cut reverts at the reverted message's place, so queued and steered prompts after it stay correct. ([#68219](https://github.com/anomalyco/opencode/pull/68219))

### Desktop

#### Bug fixes

- Cut reverts at the reverted message's place, so queued and steered prompts after it stay correct. ([#68219](https://github.com/anomalyco/opencode/pull/68219))

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.5.1)


## 2.5.0 (2026-12-09)

Updated to upstream OpenCode **2.5.0**:

### Highlights

- **One connection per remote MCP server**: Remote MCP servers now share one connection across all your open directories instead of opening one per directory, which with many directories open added up to hundreds of connections. Set `pool: false` on a server to opt out. ([#68977](https://github.com/anomalyco/opencode/pull/68977))
- **Copilot Auto tiers**: Copilot Auto adds Efficiency, Balance and Intelligence variants, and models load for `COPILOT_GITHUB_TOKEN` connections. ([#63093](https://github.com/anomalyco/opencode/pull/63093), [#69152](https://github.com/anomalyco/opencode/pull/69152))
- **Home search across the server**: Desktop Home search finds sessions by title across the whole server, not only the recent ones. ([#68892](https://github.com/anomalyco/opencode/pull/68892), [#69099](https://github.com/anomalyco/opencode/pull/69099))

### Upgrade notes

- **`plugin.use` policy is stricter.** It now checks what npm actually installs, so a Git or URL plugin needs an allow rule for its exact source (`github:acme/plugin`, `git+https://…`): wildcards such as `allow acme-*` no longer match Git or URL sources, and under `deny *` they're blocked. Aliases are checked as the real package (`x@npm:pkg` as `pkg`), and a spec npm can't parse is blocked whenever any `plugin.use` deny exists. ([#69172](https://github.com/anomalyco/opencode/pull/69172))

### Core

#### Improvements

- Add Copilot Auto tier variants and stop advertising PDF input for Gemini on Copilot chat completions. ([#63093](https://github.com/anomalyco/opencode/pull/63093), [#69148](https://github.com/anomalyco/opencode/pull/69148))
- Pool remote MCP servers that use the 2026-07-28 protocol across directories with the same config. Set `pool: false` on a server to keep one connection per directory. ([#68977](https://github.com/anomalyco/opencode/pull/68977))
- Match non-ASCII words in Code Mode tool search, honor `redirect: "manual"` and `"error"` in Code Mode `fetch`, and shorten the `execute` description to fit under 2048 characters. ([#69020](https://github.com/anomalyco/opencode/pull/69020), [#69042](https://github.com/anomalyco/opencode/pull/69042), [#69169](https://github.com/anomalyco/opencode/pull/69169))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.5.0)


## 2.4.6 (2026-12-08)

Updated to upstream OpenCode **2.4.6**:

### Highlights

- **Audio and video file reading**: Read supported audio and video files directly with the `read` tool on Gemini native APIs (`generate-content` and `interactions`), with dedicated rolling media budgets and compaction size estimates. ([#68384](https://github.com/anomalyco/opencode/pull/68384), [#68388](https://github.com/anomalyco/opencode/pull/68388))
- **Automatic media and payload recovery**: Sessions recover automatically when a provider rejects too many attachments or an oversized request body by trimming older inline media before falling back to compaction, and password-protected PDFs are caught before send. ([#68824](https://github.com/anomalyco/opencode/pull/68824), [#68911](https://github.com/anomalyco/opencode/pull/68911))
- **Inline attachment mentions in Desktop**: Pasting an image in the composer inserts an `@filename` pill at the cursor, typing `@` lists current attachments with thumbnails, and `Alt+Click` on an attachment inserts a mention. ([#68157](https://github.com/anomalyco/opencode/pull/68157))
- **Managed policy to disable remote access**: Enterprise admins can deny `experimental.server.pair` (`*`) to block pairing links, paired sessions, non-loopback requests, and remote tunnel startup while keeping local access working. ([#68919](https://github.com/anomalyco/opencode/pull/68919))

### Core

#### Improvements

- Detect and read 15 supported audio and video formats inline on Gemini native routes (`generate-content` and `interactions`), with rolling budgets (60 MiB / 4 clips down to 30 MiB / 2 clips) and size-based compaction token estimates. ([#68384](https://github.com/anomalyco/opencode/pull/68384), [#68388](https://github.com/anomalyco/opencode/pull/68388), [#68645](https://github.com/anomalyco/opencode/pull/68645))
- Add `experimental.server.pair` managed policy action to turn off server pairing, paired sessions, non-loopback HTTP requests, and remote tunnel startup. ([#68919](https://github.com/anomalyco/opencode/pull/68919))
- Add the `classify` Code Mode tool when decision models are available, add `"decision"` to `opencode.models`, and enable `opencode.session.interrupt` without `full_codemode`. ([#68644](https://github.com/anomalyco/opencode/pull/68644), [#68976](https://github.com/anomalyco/opencode/pull/68976))
- Upgrade the Code Mode JavaScript engine (`psychoscript`) from `0.11.0` to `0.15.0` and prepend a notice when `agent()` leaves a session's Code Mode guide. ([#68975](https://github.com/anomalyco/opencode/pull/68975), [#68959](https://github.com/anomalyco/opencode/pull/68959), [#68998](https://github.com/anomalyco/opencode/pull/68998))
- Allow subagent prompt automations to set a target `model` (`providerID/modelID[#variant]`) and report live `running` status for active shell and code automation runs. ([#68503](https://github.com/anomalyco/opencode/pull/68503), [#68521](https://github.com/anomalyco/opencode/pull/68521))
- Infer `http://` for loopback and `https://` for remote bare `--server` hosts, rejecting non-`http(s)` schemes at parse time. ([#68410](https://github.com/anomalyco/opencode/pull/68410))
- Forward session goal changes to ACP clients via `session_info_update` metadata (`opencode/goal`). ([#68394](https://github.com/anomalyco/opencode/pull/68394))
- Support `NPM_CONFIG_REGISTRY` and `npm_config_registry` with connect timeouts in the install script. ([#68993](https://github.com/anomalyco/opencode/pull/68993))

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)


## 2.4.5 (2026-12-05)

Updated to upstream OpenCode **2.4.5**:

### Highlights

- **MCP Servers Survive Dropped Connections**: When an MCP server drops, its tools stay available and reconnect on the next call, and new sessions start with each server's saved tool list instead of waiting for it to connect. ([#67926](https://github.com/anomalyco/opencode/pull/67926), [#67899](https://github.com/anomalyco/opencode/pull/67899))
- **New Question UI in Desktop**: Answer an agent's questions with a click, a number key or by typing your own answer, with Markdown in the question and answers checked before they're sent. Turn it off in Settings > Experimental. ([#68047](https://github.com/anomalyco/opencode/pull/68047))
- **Run an Automation Now**: Click Run now next to Pause on an active timer automation in Desktop to run it right away. It counts as a normal run, and its schedule doesn't move. ([#68034](https://github.com/anomalyco/opencode/pull/68034))

### Core

#### Improvements

- MCP servers stay usable through dropped connections: tools stay listed, the next call reconnects, failed first starts retry, and saved tool listings let new sessions start without waiting for slow servers. A server that's gone (a missing command, or a URL that answers 404 or 410) is dropped instead of retried. The `mcp_resilience` flag was removed. ([#67926](https://github.com/anomalyco/opencode/pull/67926), [#67899](https://github.com/anomalyco/opencode/pull/67899), [#67913](https://github.com/anomalyco/opencode/pull/67913), [#67896](https://github.com/anomalyco/opencode/pull/67896), [#68357](https://github.com/anomalyco/opencode/pull/68357))
- With no default model configured, `opencode run` without `-m`, ACP and API clients that don't name a model now use the model of your most recent session, and a session keeps the model it last ran on. ([#68099](https://github.com/anomalyco/opencode/pull/68099))
- Bundled ripgrep 16.0.0 with releases and put it on the shell tool's `PATH`. ([#66856](https://github.com/anomalyco/opencode/pull/66856))
- Anthropic-compatible endpoints that stream thinking without a signature (GLM, DeepSeek and others) keep their thinking across turns. If an endpoint rejects it, OpenCode retries once without it, and the new `compatibility.requireSignature` setting forces either behavior. ([#68182](https://github.com/anomalyco/opencode/pull/68182), [#68062](https://github.com/anomalyco/opencode/pull/68062))
- The Code Mode catalog now lists namespaces and pinned tools, and the model finds other tools with `search`. ([#68086](https://github.com/anomalyco/opencode/pull/68086))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.5)


## 2.4.4 (2026-12-03)

Updated to upstream OpenCode **2.4.4**:

### Highlights

- **Custom Model Responses in HTTP Hooks**: Plugins using the `session.http.request` hook can now set `event.response` to answer model HTTP requests directly, making custom gateways, mocks, and request interception straightforward. ([#67635](https://github.com/anomalyco/opencode/pull/67635))
- **Pop-Out Settings and Swatch Theme Picker**: Pop Settings into its own window with live cross-window sync, and browse themes in a searchable popover with 5-color swatches and live preview. ([#67759](https://github.com/anomalyco/opencode/pull/67759), [#67752](https://github.com/anomalyco/opencode/pull/67752))
- **Jump to Sessions by ID and Deep Links**: Paste a session ID into the Command Palette in Desktop or TUI to jump straight to any session across servers, or open sessions directly via `opencode://session/<id>` deep links. ([#67779](https://github.com/anomalyco/opencode/pull/67779), [#64180](https://github.com/anomalyco/opencode/pull/64180))
### Core

#### Improvements

- Enabled each model's recommended API from `models.dev` by default and removed the `recommended_api` flag. ([#67250](https://github.com/anomalyco/opencode/pull/67250))
- Added `experimental.tool.auto` and `experimental.permission.save` managed policy actions, with required prompts for unparseable shell commands when shell deny policies are active. ([#67687](https://github.com/anomalyco/opencode/pull/67687), [#67867](https://github.com/anomalyco/opencode/pull/67867))
- Kept both the start and end of long shell output when truncating, renamed the shell result field `outputPath` to `fullOutputPath`, and stopped deleting saved shell output when old commands are evicted. ([#67159](https://github.com/anomalyco/opencode/pull/67159), [#67421](https://github.com/anomalyco/opencode/pull/67421), [#67666](https://github.com/anomalyco/opencode/pull/67666))
- Filtered OpenRouter models using account preferences and loaded Sign in with ChatGPT models and speeds from the account's model list. ([#67375](https://github.com/anomalyco/opencode/pull/67375), [#67469](https://github.com/anomalyco/opencode/pull/67469))
- Increased the default header timeout for Gemini and DeepSeek models to 10 minutes, and added OAuth token revocation when removing GitLab, xAI, and DigitalOcean sign-ins. ([#67243](https://github.com/anomalyco/opencode/pull/67243), [#67406](https://github.com/anomalyco/opencode/pull/67406))
- Allowed `session.http.request` plugin hooks to answer model HTTP requests directly by setting `event.response`. Thanks @nv-nedelman-1. ([#67635](https://github.com/anomalyco/opencode/pull/67635))
- Allowed versioned MCP skills to run without asking by default and included attached MCP clients in MCP instructions. ([#67384](https://github.com/anomalyco/opencode/pull/67384), [#67382](https://github.com/anomalyco/opencode/pull/67382))
- Added `opencode machine update` for remote worker updates and tightened workspace sandbox confinement and per-OS path case-sensitivity. ([#67315](https://github.com/anomalyco/opencode/pull/67315), [#67202](https://github.com/anomalyco/opencode/pull/67202), [#67211](https://github.com/anomalyco/opencode/pull/67211), [#67632](https://github.com/anomalyco/opencode/pull/67632))

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.4)


## 2.4.3 (2026-11-30)

Updated to upstream OpenCode **2.4.3**:

### Highlights

- **Automations in Desktop**: Open **Automations** from the sidebar or Home to view scheduled and event-driven automations across your servers, see which session each one wakes, and pause, resume, or delete them. ([#66393](https://github.com/anomalyco/opencode/pull/66393), [#66899](https://github.com/anomalyco/opencode/pull/66899))
- **11 New Themes and Contrast Calibration**: Desktop adds Modus, Alabaster, VS Code, Cyberdream, Poimandres, Oxocarbon, Sakura, Espresso, Witch Hazel, E-Ink, and Dune, and calibrates all 35 existing non-default themes for WCAG 2.2 contrast. ([#66521](https://github.com/anomalyco/opencode/pull/66521), [#66528](https://github.com/anomalyco/opencode/pull/66528), [#66531](https://github.com/anomalyco/opencode/pull/66531))
- **OpenMono Default Font**: Code blocks and the built-in terminal in Desktop now use OpenMono with bundled Nerd Font icons by default. Existing custom font settings stay unchanged. ([#64797](https://github.com/anomalyco/opencode/pull/64797))

### Core

#### Improvements

- Voice, embedding, and transcription models are now read from model config and Console settings instead of assuming hosted voice is always enabled. ([#66627](https://github.com/anomalyco/opencode/pull/66627))
- Markdown agent files (`.opencode/agents/**/*.md` and `~/.config/opencode/agents/**/*.md`) now support an optional `name` frontmatter field to set the agent ID. ([#67051](https://github.com/anomalyco/opencode/pull/67051))
- Request bodies sent to OpenCode endpoints are now gzip-compressed. ([#67053](https://github.com/anomalyco/opencode/pull/67053))
- Claude Agent subagent processes now stop automatically once the subagent goes idle. ([#66229](https://github.com/anomalyco/opencode/pull/66229))
- Mobile push notifications now include question, answer, error, and permission details. ([#66451](https://github.com/anomalyco/opencode/pull/66451))
- Added MCP skills improvements, including per-version approval prompts when loading a skill from an MCP server. ([#66731](https://github.com/anomalyco/opencode/pull/66731))
- Added `agent()` and `llm()` with optional JSON Schema output in Code Mode (behind the `codemode_agents` flag) and native Windows machine worker support (behind the `machines` flag). ([#66278](https://github.com/anomalyco/opencode/pull/66278), [#66912](https://github.com/anomalyco/opencode/pull/66912))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.3)


## 2.4.2 (2026-11-26)

Updated to upstream OpenCode **2.4.2**:

### Highlights

- **GPT-6.2 System Prompt**: GPT-6.2 Sol and Astra, and the `gpt-latest` aliases, use a system prompt written for GPT-6.2. ([#66297](https://github.com/anomalyco/opencode/pull/66297))
- **OpenCode Go Onboarding Fix**: After you connect OpenCode, the model picker lists OpenCode Go first. ([#66363](https://github.com/anomalyco/opencode/pull/66363))
- **Esc Takes Back Your Last Message**: If the composer is empty, stopping a response with Esc before the model has written anything or called a tool removes your message and puts it back in the composer, images included, so you can edit it and send again. ([#65505](https://github.com/anomalyco/opencode/pull/65505))

### Upgrade notes

- **"Always allow" for a web fetch allows that site only.** It used to allow every URL. Approvals saved by earlier versions stay as they were. ([#66000](https://github.com/anomalyco/opencode/pull/66000))
- **Automations keep running after a failed run.** A failed run is recorded and the next one runs on schedule. Automations still pause when the session that created them or their directory is gone, or when their setup is no longer valid. A shell command in an automation's code that runs past its timeout is now stopped and fails the call instead of moving to the background. ([#66422](https://github.com/anomalyco/opencode/pull/66422), [#65626](https://github.com/anomalyco/opencode/pull/65626))
- **Sending to an archived session unarchives it.** This applies to messages, commands, skills and shell commands, including ones sent through the API. ([#66348](https://github.com/anomalyco/opencode/pull/66348))
- **Plan mode's rules are in the system prompt.** Sessions already in Plan mode get the rules once more after upgrading. ([#63669](https://github.com/anomalyco/opencode/pull/63669))

### Core

#### Improvements

- Added a system prompt for GPT-6.2. ([#66297](https://github.com/anomalyco/opencode/pull/66297))
- `generate_image` and `generate_video` run inside Code Mode instead of as top-level tools, so their definitions no longer add about 700 tokens to every request. ([#66465](https://github.com/anomalyco/opencode/pull/66465))
- Moving a session also moves its subagents. ([#66215](https://github.com/anomalyco/opencode/pull/66215))
- The `report` skill checks the docs, searches for duplicate issues and includes the relevant log lines. ([#66290](https://github.com/anomalyco/opencode/pull/66290))
- Cost estimates for service tiers that list their own prices use those prices, including their long-context rates. ([#65861](https://github.com/anomalyco/opencode/pull/65861), [#65984](https://github.com/anomalyco/opencode/pull/65984))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.2)


## 2.4.1 (2026-11-24)

Updated to upstream OpenCode **2.4.1**:

### Highlights

- **macOS 12 Session Fix**: OpenCode can save assistant messages again on the older SQLite version included with macOS 12. ([#65771](https://github.com/anomalyco/opencode/pull/65771))
- **Config-Only Providers Show Their Models**: Providers you set up only in your config, such as Ollama, now show their models in `/models` without a `/connect` login. ([#65793](https://github.com/anomalyco/opencode/pull/65793))
- **Unread `/btw` Answers**: When a side question finishes behind another side-panel tab, its tab shows an unread dot until you open it. ([#65821](https://github.com/anomalyco/opencode/pull/65821))

### Core

#### Improvements

- With `experimental.model_speeds` enabled, model service tiers are exposed as remembered speeds instead of separate model-picker entries. ([#65749](https://github.com/anomalyco/opencode/pull/65749))

#### Bug fixes

- Fixed assistant messages failing to save on macOS 12 because its system SQLite does not support the JSON operator used in v2.4.0. ([#65771](https://github.com/anomalyco/opencode/pull/65771))
- Fixed compaction retaining more recent history than `keep.tokens`, including when a single newest message already exceeds the allowance. ([#65768](https://github.com/anomalyco/opencode/pull/65768))
- Fixed occasional extra cache cost in long goal sessions after a compaction. ([#65788](https://github.com/anomalyco/opencode/pull/65788))

### TUI

#### Improvements

- With `experimental.model_speeds` enabled, `/speed` and `/fast` list the current model’s service tiers and relative prices. The `speed.list` and `speed.cycle` keybinds are available without default bindings. ([#65749](https://github.com/anomalyco/opencode/pull/65749))

#### Bug fixes

- Fixed `/models` hiding models from config-only providers such as Ollama when no `/connect` login exists. ([#65793](https://github.com/anomalyco/opencode/pull/65793))

### Desktop

#### Improvements

- With `experimental.model_speeds` enabled, models with service tiers have a speed dropdown beside the variant selector; `/speed` cycles through the available speeds. ([#65749](https://github.com/anomalyco/opencode/pull/65749))
- Layout choices in Settings now use consistent navigation-card previews and accent styling. ([#65757](https://github.com/anomalyco/opencode/pull/65757), [#65800](https://github.com/anomalyco/opencode/pull/65800))

#### Bug fixes

- Fixed `/btw` answers completed behind another side-panel tab providing no unread indication. The tab now shows a dot until viewed. ([#65821](https://github.com/anomalyco/opencode/pull/65821))
- Fixed the timeline, Home list, file viewers and tool output adding invisible or oversized stops to keyboard Tab navigation. They remain focusable by clicking for keyboard scrolling. ([#65758](https://github.com/anomalyco/opencode/pull/65758), [#65785](https://github.com/anomalyco/opencode/pull/65785))
- Fixed unwanted focus rings around clicked Settings pages, error details, What’s New and the terminal, and corrected the split button’s focus-ring corners. ([#65783](https://github.com/anomalyco/opencode/pull/65783), [#65785](https://github.com/anomalyco/opencode/pull/65785))
- Fixed folder paths showing middle-truncation markers unnecessarily at fractional UI zoom levels. ([#65225](https://github.com/anomalyco/opencode/pull/65225))

### SDK

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.1)


## 2.4.0 (2026-11-23)

Updated to upstream OpenCode **2.4.0**:

### Highlights

- **Built-In Desktop Browser**: Import your sign-ins and browsing history from Chrome, Edge, Firefox or Safari, and add extensions from Chromium browsers or the Chrome and Edge stores. Everything stays in one persistent desktop profile: chat links open signed in, your tabs survive restarts and the agent can read and drive the same pages without you switching apps. ([#63002](https://github.com/anomalyco/opencode/pull/63002), [#65073](https://github.com/anomalyco/opencode/pull/65073))
- **Automations**: Ask the agent to run a prompt, a script or a shell command on a timer, on a cron schedule or when an MCP server sends an event, and manage them with `/automation`. Set `"automations": false` in your config if you don't want them. ([#65296](https://github.com/anomalyco/opencode/pull/65296), [#65186](https://github.com/anomalyco/opencode/pull/65186))
- **Generate Videos**: When a connected provider has a video model, the agent can make videos with `generate_video`. It keeps working while the video renders and saves the files into your workspace when they're ready. ([#63666](https://github.com/anomalyco/opencode/pull/63666), [#65664](https://github.com/anomalyco/opencode/pull/65664))
- **New TUI Look**: The TUI's new designs are on by default, and the `opencode` theme is the new one. Pick `opencode-classic` in **Theme** to keep the previous colors. ([#64988](https://github.com/anomalyco/opencode/pull/64988))
- **Windows Taskbar Status**: On Windows, the taskbar button shows session progress, counts sessions that need you and flashes when a permission or question is waiting. ([#65317](https://github.com/anomalyco/opencode/pull/65317), [#65318](https://github.com/anomalyco/opencode/pull/65318), [#65319](https://github.com/anomalyco/opencode/pull/65319))

### Upgrade notes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.4.0)


## 2.3.2 (2026-11-18)

Updated to upstream OpenCode **2.3.2**:

### Highlights

- **GPT-6.2 Prompt Caching**: GPT-6.2 models don't cache a system prompt sent in the Responses `instructions` field, so every step re-billed it as uncached input. OpenCode now sends it as a leading developer message on every Responses route, including OpenAI (API key and ChatGPT sign-in), GitHub Copilot, Zen, Azure and OpenRouter, so it is cached from the second step on. ([#64542](https://github.com/anomalyco/opencode/pull/64542), [#64544](https://github.com/anomalyco/opencode/pull/64544))

### Core

#### Bug fixes

- Fixed GPT-6.2 models re-billing the system prompt as uncached input on every step. On GitHub Copilot `gpt-6.2-sol`, uncached input per step dropped from about 14,000 tokens to 3. Compaction through `/responses/compact` now reads the same cached prefix. ([#64542](https://github.com/anomalyco/opencode/pull/64542), [#64544](https://github.com/anomalyco/opencode/pull/64544))
- `webfetch` structured output no longer repeats the `url` and `format` it was called with. ([#64534](https://github.com/anomalyco/opencode/pull/64534))

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.3.2)


## 1.19.6 (2026-11-17)

Updated to upstream OpenCode **1.19.6**:

### Desktop

### Improvements
- OpenCode 1 now offers the upgrade to OpenCode 2.0. OpenCode 2 downloads in the background and installs only when you choose: Restart to upgrade, Upgrade on quit, or Later. Your sessions, projects, and settings are kept. Plugins made for OpenCode 1 need an update.

### Core

### Bugfixes
- Sessions with many images no longer send oversized requests. When the images in a session's history pass 25 MiB, the oldest are replaced with a placeholder.
- A provider error for a request body that is too large now starts compaction and a retry instead of failing the turn.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.6)


## 2.3.0 (2026-11-13)

Updated to upstream OpenCode **2.3.0**:

### Highlights

- **Background Subagents by Default**: Subagents now return immediately, continue in the background, and report back whenever they become idle. You can keep working in the parent session while multiple subagents run concurrently. ([#63382](https://github.com/anomalyco/opencode/pull/63382))
- **Quieter Transcripts by Default**: The TUI now summarizes each run of tool calls and thoughts into one collapsible activity row, so the answer is easier to follow. To see every step again, set **Verbosity** to `medium` or `high` in settings, or set `session.verbosity` in your TUI config; an existing setting is kept. ([#63207](https://github.com/anomalyco/opencode/pull/63207))
- **Jump to an Earlier Prompt**: In the desktop app, open **Jump to message** from the command palette or press `Cmd+Alt+G` (`Ctrl+Alt+G` on Windows and Linux) to search prompts across the current session and jump directly to one. ([#63585](https://github.com/anomalyco/opencode/pull/63585))

### Core

#### Improvements

- Subagents now always run in the background, return their session ID immediately, and report results to their parent whenever they become idle. ([#63382](https://github.com/anomalyco/opencode/pull/63382))
- Added experimental support for MCP events, behind the `mcp_events` flag. ([#63254](https://github.com/anomalyco/opencode/pull/63254), [#63261](https://github.com/anomalyco/opencode/pull/63261), [#63269](https://github.com/anomalyco/opencode/pull/63269))
- Shell commands now survive server handoffs and keep their output when interrupted.
- Added experimental support for moving a shell command to the background when its timeout expires, behind the `shell_timeout_background` flag. With the flag on, an explicit timeout on a background command stops it. ([#63024](https://github.com/anomalyco/opencode/pull/63024), [#63703](https://github.com/anomalyco/opencode/pull/63703))
- Local Windows shell commands now run through the process daemon.
- Added support for freeform tool input on compatible models.
- Added LM Studio decision-model support.
- Agents are now told when their session is a fork. Thanks @hasta84. ([#63235](https://github.com/anomalyco/opencode/pull/63235))
- Tool output truncation now keeps the beginning of the output and preserves a usable preview if the full output cannot be saved.
- Tail reads no longer load the entire file into memory.
- Providers can present a client certificate for gateways that require mutual TLS. Set `settings.tls` with `cert`, `key` and an optional `passphrase` on the provider; values accept `{file:}` and `{env:}` like `apiKey`. ([#61832](https://github.com/anomalyco/opencode/pull/61832))
- When a subagent goes idle while its own background work is still running, its report to the parent now says it is still running, so the parent waits for the final report instead of treating the partial answer as done. ([#63675](https://github.com/anomalyco/opencode/pull/63675))
- Code Mode gets simpler structured results from file and skill tools: `write` and `edit` return their confirmation as a string, `patch` returns an empty result, and `skill` returns the skill's directory and content. ([#63616](https://github.com/anomalyco/opencode/pull/63616), [#63635](https://github.com/anomalyco/opencode/pull/63635), [#63618](https://github.com/anomalyco/opencode/pull/63618), [#63623](https://github.com/anomalyco/opencode/pull/63623))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.3.0)


## process-daemon-v0.5.2 (2026-11-12)

Updated to upstream OpenCode **process-daemon-v0.5.2**:

opencode-pty 0.5.2 (protocol 8) from packages/process-daemon, published to npm as @opencode/pty@0.5.2.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/process-daemon-v0.5.2)


## 2.2.7 (2026-11-10)

Updated to upstream OpenCode **2.2.7**:

### Highlights

- **GitHub Copilot Auto**: Pick **Auto** in the model picker when your Copilot account has an Auto pool, and Copilot's router chooses the model for each session at the Auto discount. If routing fails, OpenCode falls back to the account's default chat model. ([#62997](https://github.com/anomalyco/opencode/pull/62997))
- **Side Panel Tab Shortcuts**: Right-click a side panel tab and choose **Close tabs to the right**. `⌘W` now closes side panel tabs wherever focus is, `⌥⌘W` or `Ctrl+Alt+W` always closes the session tab, and `⌘⇧T` reopens the last closed tab of either kind where it was. ([#62922](https://github.com/anomalyco/opencode/pull/62922))
- **Mark Sessions Read or Unread**: Open the menu on a tab, Home row, project row or inbox card and choose **Mark as unread** to keep its dot until you next visit. ([#62889](https://github.com/anomalyco/opencode/pull/62889))

### Breaking changes

#### `@opencode/ai`: `ImageResponse.image` is removed

This affects code that imports `@opencode/ai` directly. Read `response.images[0]` instead of `response.image`. ([#63011](https://github.com/anomalyco/opencode/pull/63011))

#### SDK: fewer endpoints wait for plugins to load

On a Location that is still loading plugins, `agent.list` returns the agents loaded so far, and `integration.list`, `usage.limits`, `vcs.init`, `rpc.call` and `artifact.*` no longer wait up to 5 seconds. Entries and actions that a plugin provides appear when it finishes loading, so refresh on the matching `*.updated` event. Model, provider, `generate.*`, `voice.*` and `websearch.query` endpoints still wait. ([#62796](https://github.com/anomalyco/opencode/pull/62796), [#63040](https://github.com/anomalyco/opencode/pull/63040))

### Core

#### Improvements

- **MCP Logins Stay Signed In**: Remote MCP servers that rotate refresh tokens no longer sign you out when several clients refresh at once or the token endpoint fails for a moment. ([#62827](https://github.com/anomalyco/opencode/pull/62827), [#63012](https://github.com/anomalyco/opencode/pull/63012))
- `read` accepts a negative `offset` to read from the end of a file, such as `-50` for the last 50 lines. An offset past the end returns the last lines and the file's line count instead of failing. ([#62147](https://github.com/anomalyco/opencode/pull/62147))
- When `read` can't find a file, it suggests close names: different capitalization, another extension, a small typo, or the matching path inside the project. ([#62147](https://github.com/anomalyco/opencode/pull/62147))
- Shell results end with `Exit code: N`. Commands killed by a signal show the signal name, and timeouts say how long they waited and suggest a larger timeout. ([#62141](https://github.com/anomalyco/opencode/pull/62141))
- Prompt cache warming times its pings from the model's `cache.ttl` by default (`interval: "auto"`), or every 4 minutes without a TTL. Models whose cache outlasts the warming `duration` are no longer pinged. ([#62831](https://github.com/anomalyco/opencode/pull/62831))
- When MCP servers connect, disconnect or change tools, Code Mode sends the model a short list of what changed instead of the whole tool catalog. ([#62176](https://github.com/anomalyco/opencode/pull/62176))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.7)


## 2.2.6 (2026-11-07)

Updated to upstream OpenCode **2.2.6**:

### Highlights

- **Shared MCP Connections**: Turn on pooling for an MCP server to share one connection across projects with the same setup, so you run fewer processes and start faster. ([#61185](https://github.com/anomalyco/opencode/pull/61185))
- **GUI Plugin Themes and New Slots**: GUI plugins can now add color themes, render or add actions to code blocks, and use native settings and menu components. ([#61485](https://github.com/anomalyco/opencode/pull/61485), [#61533](https://github.com/anomalyco/opencode/pull/61533), [#61527](https://github.com/anomalyco/opencode/pull/61527), [#61509](https://github.com/anomalyco/opencode/pull/61509))
- **Mobile Composer Dock**: On phones and tablets, composer actions now sit in a touch dock above the keyboard with larger buttons. ([#61773](https://github.com/anomalyco/opencode/pull/61773))
- **Scripted Runs in Worktrees**: Run `opencode run -w` to start the session in a new git worktree, or `--worktree=<name>` to name it. ([#60712](https://github.com/anomalyco/opencode/pull/60712))
- **Automatically Archived Runs**: Add `--archived` to `opencode run` to keep scripted and CI sessions out of your inbox and session lists. ([#61270](https://github.com/anomalyco/opencode/pull/61270))

### Core

#### Improvements

- Added opt-in MCP connection sharing through `pool: true`. ([#61185](https://github.com/anomalyco/opencode/pull/61185))
- Added `opencode run --archived`, which creates the session already archived so scripted and CI runs stay out of the inbox, home, and session lists. Archived sessions are also hidden from the TUI session list and skipped by `--continue`. ([#61270](https://github.com/anomalyco/opencode/pull/61270))
- Added `opencode run --worktree` (`-w`), which starts the session in a new git worktree. Use `--worktree=<name>` to choose the worktree name. It cannot be combined with `--continue` or `--session`. ([#60712](https://github.com/anomalyco/opencode/pull/60712))
- Added provider- and model-specific session warming settings, including an `interval: "auto"` mode based on cache TTL. ([#60025](https://github.com/anomalyco/opencode/pull/60025), [#60969](https://github.com/anomalyco/opencode/pull/60969))
- Added the `websearch.use` policy action and switches for enabling all feature flags with `OPENCODE_FLAGS=all` or `experimental.all_flags`. ([#61557](https://github.com/anomalyco/opencode/pull/61557), [#61826](https://github.com/anomalyco/opencode/pull/61826))
- Added an experimental bytecode VM for Code Mode. It is off by default; turn it on with `experimental.codemode_vm: true` or `OPENCODE_FLAGS=codemode_vm`. ([#62358](https://github.com/anomalyco/opencode/pull/62358))
- Added support for Microsoft Store installations of PowerShell 7 on Windows. ([#61952](https://github.com/anomalyco/opencode/pull/61952))
- Added Azure Messages support for Foundry Claude models. ([#60934](https://github.com/anomalyco/opencode/pull/60934))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.6)


## process-daemon-v0.5.0 (2026-11-06)

Updated to upstream OpenCode **process-daemon-v0.5.0**:

opencode-pty 0.5.0 (protocol 8) from packages/process-daemon, published to npm as @opencode/pty@0.5.0.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/process-daemon-v0.5.0)


## 2.2.5 (2026-10-31)

Updated to upstream OpenCode **2.2.5**:

### Highlights

- **Worktree and Shell Mode Shortcuts**: Press `⌘⌥O` on macOS or `Ctrl+Alt+O` on Windows and Linux to choose a worktree, and `⌘⌥B` or `Ctrl+Alt+B` to choose its base branch. `⌘⇧X` or `Ctrl+Shift+X` now toggles shell mode in the composer. ([#60713](https://github.com/anomalyco/opencode/pull/60713))
- **Send Quotes From the Comment Popup**: Hold `⌘` or `Ctrl` in the quote popup to turn its checkmark into send, or press `⌘Enter` or `Ctrl+Enter`, to send just that quote and comment while leaving the rest of the composer untouched. ([#60640](https://github.com/anomalyco/opencode/pull/60640))
- **Percentage Compaction Buffer**: Set `"compaction": { "buffer": "20%" }` in `opencode.json` to keep a share of each model's context window free, so one setting fits models with small and large windows. Token counts still work. ([#60647](https://github.com/anomalyco/opencode/pull/60647))

### Core

#### Improvements

- `compaction.buffer` accepts a percentage of the model's context window, such as `"20%"`, in addition to a token count. ([#60647](https://github.com/anomalyco/opencode/pull/60647))
- When `read` misses because a folder is missing, the error names that folder and the nearest one that exists. ([#60688](https://github.com/anomalyco/opencode/pull/60688))
- When `edit` can't find `oldString`, the error shows the file's closest lines, or says the change is already there. ([#60689](https://github.com/anomalyco/opencode/pull/60689))
- Calls to a tool named `bash` now run as `shell` instead of failing, with the same permissions. A plugin tool actually named `bash` still takes precedence. ([#60687](https://github.com/anomalyco/opencode/pull/60687))

#### Bug fixes

- MCP servers that send stdio messages larger than 10 MiB no longer get disconnected, and large messages are read much faster. ([#60694](https://github.com/anomalyco/opencode/pull/60694))
- Idle locations no longer restart their MCP servers right after shutting down. ([#60668](https://github.com/anomalyco/opencode/pull/60668))
- Compaction now caps its prompt at the model's context window when the input limit is larger. ([#60660](https://github.com/anomalyco/opencode/pull/60660))
- LiteLLM context window errors now trigger compaction instead of stopping the session. ([#60692](https://github.com/anomalyco/opencode/pull/60692))
- Reasoning is no longer turned into plain text when you switch models or resume an interrupted response, which caused request errors on some providers. ([#60498](https://github.com/anomalyco/opencode/pull/60498))

### TUI

#### Bug fixes

- The connect menu no longer lists MCP servers, which are managed in their own place. ([#60675](https://github.com/anomalyco/opencode/pull/60675))

### Desktop

#### Improvements

- Added keyboard shortcuts to choose a worktree and its base branch, shown in tooltips, and a shortcut to toggle shell mode. The worktree path can be selected to copy the full directory. ([#60713](https://github.com/anomalyco/opencode/pull/60713))
- Hold `⌘` or `Ctrl` in the quote popup to send a quote and its comment directly. ([#60640](https://github.com/anomalyco/opencode/pull/60640))
- Added flat input surfaces and a compact input size. ([#60598](https://github.com/anomalyco/opencode/pull/60598))

#### Bug fixes

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.5)


## 2.2.2 (2026-10-30)

Updated to upstream OpenCode **2.2.2**:

### Highlights

- **Image Generation by Default**: When a connected provider supports image models, agents can now use `experimental_image_generate` without additional configuration. Set its preferred model through `experimental.image_generate.model`. ([#60258](https://github.com/anomalyco/opencode/pull/60258))
- **Faster Worktree Selection**: On the new-session screen, click the current Git branch to open that project’s “Run session in” worktree picker directly. ([#60263](https://github.com/anomalyco/opencode/pull/60263))
- **Unified Quotes and Annotations**: Timeline quotes, terminal quotes, and browser annotations now share a compact optional-comment editor, while source highlights remain attached to local drafts. ([#60164](https://github.com/anomalyco/opencode/pull/60164))

### Core

#### Improvements

- Enabled `experimental_image_generate` by default when an image-capable provider is connected. ([#60258](https://github.com/anomalyco/opencode/pull/60258))
- Recorded the start time of each session’s latest execution.

#### Bug fixes

- Rejected persistent terminal requests whose working directory no longer exists.
- Preserved media when sessions are forked or imported.
- Associated image-generation notices with the correct background job.

### TUI

#### Bug fixes

- Preserved captured attachments and their original source paths. Thanks [@OpeOginni](https://github.com/OpeOginni). ([#60222](https://github.com/anomalyco/opencode/pull/60222))
- Prevented middle-truncated paths from overflowing at very narrow terminal widths.
- Improved Go usage-limit messages with the reset time and account page link.
- Correctly typed and displayed Go and ChatGPT usage-limit errors.

### Desktop

#### Improvements

- Made the Git branch on the new-session screen open the current project’s worktree picker directly. ([#60263](https://github.com/anomalyco/opencode/pull/60263))
- Unified timeline quotes, terminal quotes, and browser annotations around one optional-comment workflow. ([#60164](https://github.com/anomalyco/opencode/pull/60164))
- Restored classic question cards by default and added **Settings → Experimental → New question UI** for the redesigned keyboard-oriented dock. ([#59723](https://github.com/anomalyco/opencode/pull/59723))
- Added a side-panel tab menu and kept close buttons visible when tabs overflow.
- Moved user-message actions into a compact menu.
- Redesigned the active todo pill to show the current task and concurrent work more clearly.
- Added consistent styling for searchable dialogs and composer pills.

#### Bug fixes

- Stopped queued prompts from dropping frames as their content grows.
- Counted queued quotes and browser annotations as attachments.
- Reported failures to persist composer attachments through the normal error UI.
- Made Markdown fragment links scroll to the referenced heading.
- Kept each tab’s timeline state when switching directories.
- Ordered the inbox’s **Working** shelf by execution start time.
- Fixed side-panel launchers and automatic closing when the final tab is removed.
- Focused the matching navigation arrow while reviewing changes.
- Preserved pending model labels only when a queued prompt actually changes models.
- Added reset details, an account link, and a composer tray for Go usage limits.

### SDK

#### Improvements

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.2)


## 2.2.1 (2026-10-29)

Updated to upstream OpenCode **2.2.1**:

### Highlights

- **Keep Working Toward a Goal**: Run `/goal <objective>` in the TUI or Desktop to let the session continue until a reviewer confirms the objective is met. Use `/goal pause`, `/goal resume`, or `/goal clear` to control it. ([#59437](https://github.com/anomalyco/opencode/pull/59437))
- **Generate Images**: Enable `experimental.image_generate` to let agents create or edit images with the new `image_generate` tool. You can optionally set its default model with `experimental.image_generate.model`. ([#59939](https://github.com/anomalyco/opencode/pull/59939), [#60096](https://github.com/anomalyco/opencode/pull/60096))
- **Inspect Background Shells**: Click a running shell in the Desktop activity pill to see its live output and stop it without leaving the menu. ([#59496](https://github.com/anomalyco/opencode/pull/59496))
- **New Default Model Picker**: Search favorites, recent models, providers, and variants from the redesigned model picker, which is now the default in Desktop. ([#59997](https://github.com/anomalyco/opencode/pull/59997))

### Breaking changes

#### `@opencode/ai` provider removals and renames

These changes affect code that imports `@opencode/ai` directly. They don't change the CLI, Desktop, or the HTTP API.

- The fal, Black Forest Labs, Replicate, and Stability providers are removed, along with their `./providers/fal`, `./providers/black-forest-labs`, `./providers/replicate`, and `./providers/stability` entry points. ([#59977](https://github.com/anomalyco/opencode/pull/59977))
- Five legacy entry points are removed. Import the nested paths instead, which 2.2.0 already exports: `./providers/amazon-bedrock-mantle` → `./providers/amazon-bedrock/mantle`, and `./providers/google-vertex-chat`, `-interactions`, `-mistral`, and `-responses` → `./providers/google-vertex/chat`, `/interactions`, `/mistral`, and `/responses`. ([#59506](https://github.com/anomalyco/opencode/pull/59506))
- Each provider's `configure()` input type is now named `Config`, for example `Groq.LanguageModelOptions` → `Groq.Config`, and `model()` settings are optional when every setting is optional. ([#59765](https://github.com/anomalyco/opencode/pull/59765))

### Core

#### Improvements

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v2.2.1)


## 1.19.5 (2026-10-28)

Updated to upstream OpenCode **1.19.5**:

### Core

### Bugfixes
- Failed TUI worker requests now return an error instead of leaving the caller hanging. (@Nowaker)

**Thank you to 1 community contributor:**
- @Nowaker:
  - fix(opencode): answer a failed TUI worker request instead of hanging (#54936)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.5)


## 1.19.4 (2026-10-23)

Updated to upstream OpenCode **1.19.4**:

### Core

### Improvements
- Upgraded the bundled Bun runtime to 1.4.4, which includes [security fixes](https://bun.com/blog/bun-v1.4.4#security) for Brotli, TLS, HTTP/1.1, HTTP/2, HTTP/3, WebSocket, and `fetch`, and updates root certificates to NSS 3.131.1.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.4)


## 1.19.3 (2026-10-17)

Updated to upstream OpenCode **1.19.3**:

### Core

### Improvements
- Configure model reasoning options to generate reasoning variants, replacing catalog variants while preserving your configured variant overrides.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.3)


## 1.19.2 (2026-10-16)

Updated to upstream OpenCode **1.19.2**:

### Core

### Bugfixes
- OpenCode 1 now stays on the 1.x release line: update checks use only the npm `opencode-ai` latest version, so 1.x installs are never offered a 2.x build as a regular update.
- Upgrading to OpenCode 2 remains a separate, explicit choice through the 2.0 offer in `/update` or `opencode upgrade --major`.
- Fix upgrades for installs managed by yarn.
- Skip 1.x updates for Homebrew Core installs, which now track OpenCode 2, and check tap and Chocolatey availability before offering an update.
- The install script refuses to install 2.x versions.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.2)


## 1.19.0 (2026-10-11)

Updated to upstream OpenCode **1.19.0**:

### Core

### Improvements
- Run `opencode upgrade --major` to upgrade to OpenCode 2.

### Bugfixes
- Allow the OpenAI `ultrafast` service tier.
- Validate PTY connection origins and tickets before checking whether a PTY exists.

### TUI

### Improvements
- Use `/update` to install OpenCode updates or upgrade to OpenCode 2; updates are no longer installed automatically.

**Thank you to 1 community contributor:**
- @dc85:
  - docs(web): add Exo Free to Zen docs (#53622)
  - fix(stats): attribute exo usage to an unknown provider (#53621)
  - docs(web): remove Fledge Alpha Free from Zen docs (#53984)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.0)


## 1.18.35 (2026-10-07)

Updated to upstream OpenCode **1.18.35**:

### Core

### Improvements
- Added canonical redirects and JSON and Markdown data formats for agent-readable stats.

### Bugfixes
- xAI tool results now include supported images, while unsupported image formats are skipped. (@Jaaneek)

**Thank you to 3 community contributors:**
- @dc85:
  - docs(web): add Fledge Alpha Free to Zen docs (#52895)
- @jm0ney337:
  - docs(ecosystem): add opencode-supabase to ecosystem plugins (#49848)
- @Jaaneek:
  - fix(opencode): bump @ai-sdk/xai to 3.0.139 so tool-result images reach xAI (#53549)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.35)


## 1.18.34 (2026-10-01)

Updated to upstream OpenCode **1.18.34**:

### Core

### Bugfixes
- Send namespaced session and parent-session identity headers with model requests.
- Re-sign locally compiled macOS binaries so they run reliably on macOS 27+. (@ryangamerdev)
- Sign macOS CLI release binaries with a Developer ID.

**Thank you to 3 community contributors:**
- @dc85:
  - docs(web): correct GPT 6.1 Sol cache pricing (#52176)
- @metal-huang:
  - fix(tui): use path.sep for plugin name extraction in /status dialog (#52328)
- @ryangamerdev:
  - fix(opencode): ad-hoc re-sign darwin binaries after local compile (#52183)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.34)


## 1.18.33 (2026-09-28)

Updated to upstream OpenCode **1.18.33**:

### Core

### Bugfixes
- Cloudflare AI Gateway models now honor provider response and stream timeouts. (@danlapid)
- MCP browser launch failures are now reported when the launcher exits immediately.
- Debug configuration output now redacts credentials and sensitive headers.
- Gemini thinking defaults and effort options now match the supported controls across model generations. (@markmcd)

**Thank you to 5 community contributors:**
- @dc85:
  - docs(web): add Claude Opus 5.5, GPT 6 Sol, and GPT 6 Luna to Zen (#50708)
- @vglafirov:
  - maint(gitlab): bump gitlab-ai-provider to 6.16.0 (#50742)
- @markmcd:
  - fix(gemini): switch thinking default logic (#50841)
- @remorses:
  - docs(web): link kimaki to product website (#49735)
- @danlapid:
  - fix(opencode): apply provider timeouts to Cloudflare AI Gateway models (#51549)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.33)


## 1.18.32 (2026-09-22)

Updated to upstream OpenCode **1.18.32**:

### Core

### Bugfixes

- Fixed Bedrock image attachments so they are only hoisted for Claude, Nova, and Llama 4 models.
- Fixed Together AI streaming usage reporting.

**Thank you to 1 community contributor:**
- @dc85:
  - docs: add DeepSeek V4.1 Flash to Zen (#49897)
  - feat: add Grok 4.7 to Zen and Go (#50288)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.32)


## 1.18.31 (2026-09-15)

Updated to upstream OpenCode **1.18.31**:

### Core

### Bugfixes

- Restored ACP session model, effort, mode, and reasoning chunk boundaries when loading, resuming, or forking sessions. (@JacobNWolf)

### TUI

### Bugfixes

- Show remote config authentication errors during startup and exit with a failure status.

### Extensions

### Improvements

- Request summarized adaptive thinking for GitHub Copilot models.

**Thank you to 4 community contributors:**
- @heimoshuiyu:
  - feat(console): add batch workspace block endpoints (#48491)
- @JacobNWolf:
  - fix(acp): restore session options and reasoning boundaries (#48225)
- @R-Taneja:
  - chore(deps): bump @ai-sdk/gateway to 3.0.191 (#48710)
- @MatthewFeroz:
  - fix(ui): add Merge Gateway logo (#42015)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.31)

## 1.18.30 (2026-09-09)

Updated to upstream OpenCode **1.18.30**:

### Core
### Improvements
- Added the Astra system prompt for GPT-6 models.

### Bugfixes
- Preserved Bedrock DeepSeek model IDs, including ARN-based IDs, so they resolve correctly. (@YeEmrick)
- Updated the Azure provider SDK to pick up compatibility fixes.
- Updated the OpenAI provider SDK to pick up compatibility fixes.
- Added reasoning effort variants for supported GitLab GPT and Claude models. (@far-ouq)

**Thank you to 3 community contributors:**
- @heimoshuiyu:
  - fix(console): openai usage normalization and tier threshold config (#47342)
- @far-ouq:
  - fix(opencode): add GitLab reasoning variants (#47306)
- @YeEmrick:
  - fix: preserve Bedrock DeepSeek model ids (#34441)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.30)

## 1.18.29 (2026-09-05)

Updated to upstream OpenCode **1.18.29**:

### Core

### Bugfixes

- Allow Codex OAuth model filtering to recognize integer GPT versions like `gpt-6`
- Fixes issue of gpt-6-astra not showing up for openai subscription users

**Thank you to 2 community contributors:**
- @Peter267:
  - docs(zh): fix bold rendering by adding spaces around asterisks (#46231)
- @heimoshuiyu:
  - feat(console): add quota reset support action (#47313)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.29)

## 1.18.27 (2026-09-03)

Updated to upstream OpenCode **1.18.27**:

### Core

### Bugfixes

- Default provider header timeouts to five minutes so slow model startups fail less often.
- Default streamed chunk timeouts to five minutes, with `false` supported to disable them.
- Let Anthropic `thinking.blockBinding` opt out via config when you need to keep the provider default. (@dkindlund)
- Limit Anthropic thinking block binding to Claude 5.1+ models so older deployments do not reject requests.
- Avoid unhandled errors when canceling timed-out SSE reads. (@AlexanderWillner)

**Thank you to 2 community contributors:**
- @AlexanderWillner:
  - fix(provider): handle SSE reader cancel rejections (#44944)
- @dkindlund:
  - fix(opencode): let config opt out of Anthropic thinking blockBinding (#46820)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.27)

## 1.18.26 (2026-09-02)

Updated to upstream OpenCode **1.18.26**:

### Core

### Bugfixes

- Claude 5 sessions now tolerate stale thinking blocks instead of failing after prompt or tool changes.
- Bedrock GPT-5.6 models now accept `none` reasoning effort.
- Bedrock reasoning and replay handling is more reliable. (@pengzh1)
- Tool call timing now stays accurate when tools update their metadata while still running. (@bartlettroscoe)
- `apply_patch` no longer emits an empty move path in permission metadata. (@altendky)

### Improvements

- Azure CLI sign-in now asks for the resource name directly instead of querying Azure management APIs.

### Desktop

### Bugfixes

- Session renames now save reliably from the title editor and tab context menu.

**Thank you to 3 community contributors:**
- @altendky:
  - fix(opencode): omit empty apply patch move path (#45329)
- @pengzh1:
  - fix(core): bump @ai-sdk/amazon-bedrock to 4.0.166 for reasoning and replay fixes (#45520)
- @bartlettroscoe:
  - fix(core): Fix for incorrect time.start reset in tool call logging (#32574) (#32596)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.26)

## 1.18.25 (2026-08-28)

Updated to upstream OpenCode **1.18.25**:

### Core
### Bugfixes
- Fixed Azure authentication so Azure CLI sign-in works without requiring Bun.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.25)

## 1.18.23 (2026-08-26)

Updated to upstream OpenCode **1.18.23**:

### Core

### Bugfixes

- Fixed Cloudflare AI Gateway routing for third-party providers so non-Workers models work through the gateway's REST API. (@superhighfives)
- Fixed Anthropic models through Cloudflare AI Gateway by converting dotted model IDs like `claude-haiku-4.5` to the dashed slug Anthropic expects. (@superhighfives)
- Fixed parent session IDs being sent in request headers for session-aware providers.

### TUI

### Bugfixes

- Fixed GitHub auth for immutable OIDC subject tokens.

**Thank you to 1 community contributor:**
- @superhighfives:
  - fix(provider): send Anthropic's dashed native slug through the AI Gateway (#44281)
  - fix(provider): route non-native Cloudflare AI Gateway providers via the REST API (#44828)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.23)

## 1.18.22 (2026-08-25)

Updated to upstream OpenCode **1.18.22**:

### Core

### Bugfixes

- Removed outdated OpenCode Go first-month discount messaging and pricing.
- Fixed OpenCode device login links when servers return relative verification URLs or use a base path.
- Fixed `textVerbosity` being sent to OpenAI-compatible providers that do not support it. (@joelstucki-taulia)
- Updated the Amazon Bedrock provider for compatibility fixes.

### Desktop

### Bugfixes

- Keep model provider headers visible while scrolling the model picker.

**Thank you to 1 community contributor:**
- @joelstucki-taulia:
  - fix(provider): guard textVerbosity injection for @ai-sdk/openai-compatible providers (#43915)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.22)

## 1.18.21 (2026-08-22)

Updated to upstream OpenCode **1.18.21**:

### Core

### Bugfixes

- Continue responses when a model reports an unknown finish reason instead of stopping early
- Route Vertex AI `eu` and `us` multi-region Gemini requests through REP endpoints

### Desktop

### Bugfixes

- Keep file search results visible while the next search is loading
- Register the archive session command in both desktop layouts (@NathanTCode)

**Thank you to 1 community contributor:**
- @NathanTCode:
  - fix(app): register archive session command in both layouts (#41741)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.21)

## 1.18.19 (2026-08-21)

Updated to upstream OpenCode **1.18.19**:

### Core

### Improvements

- Added native OpenAI and Anthropic passthroughs for Cloudflare AI Gateway models.
- Matched Codex rate limits more closely to ChatGPT subscription limits. (@GameOn223)

### Bugfixes

- Removed built-in Qwen sampling defaults that could send unsupported settings.
- Properly show authenticated providers in `/connect`. (@OpeOginni)
- Ignore malformed model pricing instead of breaking usage cost calculation.
- Fall back when OpenAI websocket requests exceed message size limits.
- Forward ChatGPT workspace compute residency to Codex requests.
- Updated the default Console URL used by account connection flows.
- Enabled web search when using the OpenCode Go provider.
- Preserved compatibility with existing v1 databases.

### Desktop

### Bugfixes

- Kept saved server details editable in the server dialog.

**Thank you to 4 community contributors:**
- @TechyAditya:
  - fix(skills): Update global config path in documentation (#42337)
- @GameOn223:
  - tweak: match codex limits for openai models exactly when using chatgpt subscription (#39082)
- @OpeOginni:
  - fix(opencode): properly show authed providers on /connect command (#39915)
- @bhuvan2134686:
  - docs: add SCX.ai to the providers list (#42520)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.19)

## 1.18.18 (2026-08-13)

Updated to upstream OpenCode **1.18.18**:

### Core
### Bugfixes
- Select the Kimi system prompt correctly for official Moonshot and Kimi providers
- Fix xhigh reasoning effort for xai models

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.18)

## 1.18.16 (2026-08-11)

Updated to upstream OpenCode **1.18.16**:

### Core

### Bugfixes

- Ignore unknown top-level config fields instead of failing config parsing
- Register projects opened from Home so they are available to the rest of the app

### Desktop

### Improvements

- Open the project menu with a right-click in Home

### Bugfixes

- Fall back to listing and matching local directories when the project picker server does not support search
- Use 词元 instead of 令牌 for token-related labels in Simplified Chinese (@Speechlessmanbilibili)
- Keep the macOS app running after the last window closes and reopen a window when the app is activated

**Thank you to 1 community contributor:**
- @Speechlessmanbilibili:
  - fix(i18n): use 词元 instead of 令牌 for token in zh locale (#40977)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.16)

## 1.18.15 (2026-08-08)

Updated to upstream OpenCode **1.18.15**:

### Core

### Bugfixes

- Chronological message ordering now stays correct even when imported or legacy message IDs are out of order.
- Revert and fork actions now use real message chronology instead of message ID ordering.
- Truncation cleanup now removes stale files by file timestamp more reliably.
- Repeated compaction now keeps earlier tool-call history in summaries instead of dropping orphaned results.
- Blob-based attachments now load correctly in the web UI. (@rexdotsh)

### Desktop

### Improvements

- Added much broader locale coverage across the desktop app.
- Export full session transcripts as JSON from the UI.

### Bugfixes

- Session timelines now respect chronological message boundaries more reliably.
- Stored messages now stay ordered by creation time.
- Session lists now sort by persisted activity time more reliably.
- Language names now stay native in the locale picker.
- Filled in missing translations across existing locales.

**Thank you to 3 community contributors:**
- @rexdotsh:
  - fix(server): allow blob attachments in web UI (#40692)
- @ayubun:
  - fix(tui): support copying over ssh with `set-clipboard on` tmux config (#30472)
- @dangooddd:
  - feat(tui): add cursor style configuration (#32295)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.15)

## 1.18.14 (2026-08-06)

Updated to upstream OpenCode **1.18.14**:

### Core

### Improvements

- Simplified xAI login to a single device-code flow that works better in headless and remote environments.

### Bugfixes

- Preserved structured mid-stream provider errors so compatible providers can retry failed responses.
- Retried more transient provider and network errors instead of failing immediately.
- Counted cache writes in ACP usage totals.
- Logged remote workspace 5xx response bodies in the host logs to make proxy failures easier to debug. (@jamesmurdza)
- Stopped sending the host `directory` path to remote workspaces so prompts resolve from the remote project root. (@jamesmurdza)
- Waited for queued ACP session updates before ending a turn.

**Thank you to 1 community contributor:**
- @jamesmurdza:
  - fix(server): don't forward host directory to remote workspace (#40136)
  - fix(server): log upstream 5xx bodies from proxied workspace requests (#40135)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.14)

## 1.18.13 (2026-08-05)

Updated to upstream OpenCode **1.18.13**:

### TUI
### Bugfixes
- GitHub pull request reviews now include the pull request number and URL in context.

### Desktop
### Bugfixes
- Fixed several right-to-left layout issues across tabs, drawers, resizing, and titlebar interactions.
- Fixed shared right-to-left UI behavior such as directional icons and drawer placement.
- Sessions without titles now fall back to generated names instead of appearing blank.
- Moved markdown parsing off the main thread to keep the app more responsive while rendering messages.

### Improvements
- Localized more desktop UI copy, including native menus, update dialogs, and help content.
- Added early right-to-left layout support across the app and session views.
- Added locale-aware plural rules so translated counts and summaries read correctly.
- Expanded translation coverage and added more supported desktop languages.

**Thank you to 1 community contributor:**
- @amypoolside:
  - docs: add Poolside provider setup (#39187)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.13)

## 1.18.12 (2026-08-04)

Updated to upstream OpenCode **1.18.12**:

### Core
### Bugfixes
- Fixed Azure GPT-5.5+ completion requests failing when reasoning is enabled. (@frederiknsgo)

### Desktop
### Bugfixes
- Reduced composer lag when drafts include large pasted images or attachments.
- Let project search match any known recent project instead of only the first five. (@NumerousJLs)
- Cleared stale assistant errors from the timeline once the same turn resumes streaming.
- Skipped legacy config reads against v2 servers to avoid spurious config loading issues. (@resetsix)

**Thank you to 4 community contributors:**
- @resetsix:
  - fix(app): skip legacy config reads for v2 (#40211)
- @NumerousJLs:
  - fix(app): search every known project in the open project dialog (#40202)
- @MagnumGoYB:
  - docs: remove obsolete vouch system section (#40266)
- @frederiknsgo:
  - fix: gpt-5.5+ in combination with azure fails with reasoningEffort (#40265)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.12)

## 1.18.11 (2026-08-02)

Updated to upstream OpenCode **1.18.11**:

### Core

### Bugfixes

- Stopped MCP SSE connections from getting stuck in reconnect loops after server error responses.
- Fixed provider model configs that use interleaved reasoning fields like `reasoning_text` or custom field names.

### Desktop

### Bugfixes

- Open external links in the system browser instead of inside the app.
- Fixed stale session tab state in the desktop title bar. (@OpeOginni)
- Open the legacy directory picker at your home folder when no home path is loaded yet.
- Prevent the file tree tab from clipping when resized smaller. (@OpeOginni)
- Fixed debug gutter labels and values misaligning.

**Thank you to 2 community contributors:**
- @devennavani:
  - docs: add Modal provider setup (#39710)
- @OpeOginni:
  - fix(app): prevent file tree tab clipping (#39770)
  - fix(app): prevent stale session tab reads (#39767)
  - fix(app): prevent stale prompt control reads (#39842)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.11)

## 1.18.10 (2026-07-31)

Updated to upstream OpenCode **1.18.10**:

### Core
- Discover available Modal models automatically. (@devennavani)

### Desktop
### Improvements
- Prevent adding the same attachment more than once.
- Always show the new session button.
- Improve toast notifications with better stacking, dismissal, and mobile layout.
- Refine tab hover, active, and overflow states.

### Bugfixes
- Repair malformed saved tabs so broken tab state no longer persists across launches. (@OpeOginni)
- Hide the model variant selector until model data finishes loading.
- Preserve the custom agent picker for existing users.

**Thank you to 3 community contributors:**
- @lakshyaag-tavily:
  - docs(ecosystem): add opencode-tavily plugin (#38709)
- @devennavani:
  - feat: discover Modal models (#39066)
- @OpeOginni:
  - fix(app): repair malformed persisted tabs (#39645)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.10)

## 1.18.9 (2026-07-29)

Updated to upstream OpenCode **1.18.9**:

### Core
### Bugfixes
- Restored compatibility with legacy MCP SDK clients.

### Desktop
### Bugfixes
- Fixed a Solid cleanup crash that could break navigation in the desktop app.
- Fixed home session loading so the session list can update without suspending the whole page.

### Improvements
- Removed the extra vertical borders from the V2 home projects view.
- Added an opt-in V2 desktop sidecar backed by the bundled CLI service.
- Added collapsible model provider sections in V2 settings.

**Thank you to 1 community contributor:**
- @roborew:
  - fix(desktop): patch @dnd-kit/solid to preserve core scroll plugins (#38119)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.9)

## 1.18.7 (2026-07-28)

Updated to upstream OpenCode **1.18.7**:

### Desktop
### Bugfixes
- Remove the extra titlebar inset in fullscreen on macOS.
- Keep command palette entries from reappearing incorrectly when shadowed commands are removed.
- Add scrolling to the project selector dropdown when the list is long. (@david1gp)

**Thank you to 2 community contributors:**
- @ProdigyRahul:
  - fix(ui): keep mutable selects open (#39027)
- @david1gp:
  - fix(app): add scroll to project selector dropdown (#39016)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.7)

## 1.18.6 (2026-07-27)

Updated to upstream OpenCode **1.18.6**:

### Core
### Bugfixes
- Fixed branch-specific repository caches so refreshing one reference no longer moves another branch checkout.

### Desktop
### Improvements
- Improved compatibility with the newer client API across directory, project, session, and terminal flows.

### Bugfixes
- Fixed legacy MCP state refreshing when opening a V1 workspace.
- Fixed provider lists not refreshing after connecting a provider or finishing provider OAuth on V1 servers.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.6)

## 1.18.5 (2026-07-25)

Updated to upstream OpenCode **1.18.5**:

### Core
### Bugfixes
- Improve Claude adaptive thinking handling across more response shapes.
- Avoid OpenAI Responses phase handling that could break some conversations.
- Preserve grep symlink paths in search results. (@remixz)
- Preserve Mistral reasoning history across turns.
- Stabilize Mistral prompt caching.
- Use the correct prompt cache keys for each SDK.
- Fix MiniMax M3 thinking variant selection.

### Desktop
### Improvements
- Support the current server terminal transport.
- Support current-server review data in the desktop app.
- Update server discovery flows for current servers.
- Support current-server session actions, including prompts and commands.
- Render current-server session timelines.
- Stream current-server events in the desktop app.
- Detect legacy and current servers so the desktop app can work with both.

### Bugfixes
- Restore optimistic timeline updates while responses are still streaming.
- Hide legacy-only features when connected to current servers.
- Preserve inline file mentions when sending prompts to legacy servers.
- Stop auto-accepting config permissions on current servers.
- Keep current servers out of the legacy layout.
- Show plain file contents in file-specific tabs instead of review diffs.
- Keep the prompt input agent toggle in sync.
- Keep paginated session timelines in the right order.
- Restore directory-scoped session status for legacy servers.
- Reload legacy session progress after hydration.

**Thank you to 2 community contributors:**
- @dleopold:
  - fix(app): classify existing web profiles for layout transition (#38117)
- @remixz:
  - fix(opencode): preserve grep symlink paths (#38581)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.5)

## pr-38252-videos (2026-07-22)

Updated to upstream OpenCode **pr-38252-videos**:

Before/after verification recordings for PR #38252.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/pr-38252-videos)

## 1.18.4 (2026-07-21)

Updated to upstream OpenCode **1.18.4**:

### Core

### Improvements

- Use adaptive thinking controls for Kimi models on Anthropic-compatible providers, with summarized reasoning output by default. (@chouqin)

### Bugfixes

- Reduce OpenAI provider header timeouts during slow connection setup.
- Respect provider-defined reasoning options instead of falling back to the wrong reasoning controls.
- Restore Azure Cognitive Services endpoint support for Azure-hosted models.

### Desktop

### Improvements

- Sync the embedded terminal theme with the app theme.
- Improve the review panel so open file tabs can stay aligned with the current diff view.
- Rewrite the v2 prompt input for more reliable command, context, shell, attachment, and history interactions.
- Improve review panel resizing and sticky controls.

### Bugfixes

- Preserve command drafts in the command menu.
- Avoid session view failures when message parent links are missing.
- Prevent sending empty prompt text parts.
- Restore model variant selection accessibility.
- Show keybind tooltips on prompt input controls. (@ProdigyRahul)
- Deduplicate repeated file entries in diff summaries.
- Prevent recovery window handling from touching destroyed windows.

**Thank you to 3 community contributors:**
- @jerome-benoit:
  - fix(nix): relax Bun version check for desktop build (#36767)
  - fix(nix): restore desktop integration (#37197)
- @ProdigyRahul:
  - fix(app): show keybind tooltips on prompt input controls (#37824)
- @chouqin:
  - feat(opencode): use adaptive thinking effort for kimi family on anthr… (#37696)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.4)

## 1.18.3 (2026-07-17)

Updated to upstream OpenCode **1.18.3**:

### Core
### Improvements
- Added an Up Arrow shortcut to close the subagent picker when the first item is selected.

### Desktop
### Bugfixes
- Fixed home page scrolling so sticky headers and the session list behave correctly.
- Fixed startup readiness so WSL server loading is included before the desktop app reports ready.
- Removed the inactive help button from the app layout.
- Fixed custom agent selector visibility when custom agents are available.

### Improvements
- Home page command palette search can now find and open sessions.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.3)

## 1.18.2 (2026-07-16)

Updated to upstream OpenCode **1.18.2**:

### Core

### Bugfixes

- Stopped subagents from launching nested subagents by default, with a configurable `subagent_depth` limit when needed.
- Improved default reasoning depth for Meta models.

### Desktop

### Improvements

- Added `Mod+N` as another shortcut for opening a new tab.

### Bugfixes

- Restored the Help button in release builds.
- Kept sessions with `null` archive times visible instead of dropping them from the home list.
- Hid the drawer close button on Windows where it conflicts with the window chrome.

**Thank you to 1 community contributor:**
- @BB-84C:
  - fix(core): tolerate AlreadyExists in FSUtil.ensureDir (#36542)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.2)

## 1.18.1 (2026-07-15)

Updated to upstream OpenCode **1.18.1**:

### Desktop
### Bugfixes
- Fixed spacing between model provider sections in Settings.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.18.1)

## 1.17.20 (2026-07-14)

Updated to upstream OpenCode **1.17.20**:

### Core
### Bugfixes
- Removed an obsolete Codex workaround that could interfere with OpenAI Luna Responses Lite requests.

### Improvements
- Updated Azure AI support for GPT-5.6.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.20)

## 1.17.18 (2026-07-10)

Updated to upstream OpenCode **1.17.18**:

### Core

### Bugfixes

- Prevent crashes and bad pricing data when GitHub Copilot returns models with a zero billing batch size.

### Improvements

- Add a model-specific system prompt for Meta Muse Spark.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.18)

## 1.17.15 (2026-07-08)

Updated to upstream OpenCode **1.17.15**:

### Core
### Bugfixes
- Better classify Z.ai context-window overflow errors so oversized requests surface the right failure mode (@fengjikui)
- Handle unavailable config directories more gracefully when reading config files

### Desktop
### Improvements
- Restore model details tooltips in the model picker (@arvsrn)
- Refresh the v2 command palette to better match the rest of the new desktop UI (@arvsrn)

### Bugfixes
- Make terminal shortcuts take priority when the terminal is focused
- Show unread state on tabs with pending questions
- Keep session tab titles available after reloads while session data is still loading
- Apply theme changes only after you select them in Settings
- Fix macOS titlebar appearance mismatches in Sequoia and adjust traffic light placement (@arvsrn)

**Thank you to 3 community contributors:**
- @arvsrn:
  - feat(app): align cmd k menu with v2 styles (#35152)
  - feat(app): visual improvements (#35134)
  - feat(app): reintroduce model context tooltip in model selector (#35087)
  - feat(app): change traffic light position, fix sequoia bug (#35081)
- @StarpTech:
  - fix(core): expand home-relative permission paths (#35737)
- @fengjikui:
  - fix(llm): classify zai token limit overflow (#35671)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.15)

## 1.17.13 (2026-07-02)

Updated to upstream OpenCode **1.17.13**:

### Core

### Bugfixes

- Force reasoning mode for OpenAI-compatible reasoning models so reasoning settings apply reliably on custom deployments
- Stop replaying stale GitHub Copilot response item IDs, avoiding follow-up request failures

### Desktop

### Bugfixes

- Let question prompts be minimized and restored without dismissing them (@arvsrn)
- Clean up stale empty and old draft store files to reduce desktop state buildup
- Keep pending question requests open while reviewing them, instead of dismissing them accidentally (@eXamadeus)
- Keep session page failures scoped to the affected tab instead of breaking the whole app

### Improvements

- Improve markdown and message layout alignment in the v2 session UI (@arvsrn)
- Add a searchable v2 model picker and model management flow in the composer (@arvsrn)
- Show a hover preview for session tabs with the project, path, branch, and server (@usrnk1)
- Streamline WSL server setup with clearer distro checks and install flows (@arvsrn)
- Keep desktop tabs scoped to each window so windows restore their own tab sets

**Thank you to 3 community contributors:**
- @arvsrn:
  - feat(app): v2 wsl ui (#34233)
  - feat(app): composer improvements (#34720)
  - feat(app): more v2 ui alignment (#34465)
  - feat(app): minor fixes (#34748)
- @eXamadeus:
  - fix(app): question UI fixes and UX improvements (#34116)
- @usrnk1:
  - feat(desktop): session tab hover preview popover (#34678)
  - feat(desktop): improve markdown heading spacing in session timeline (#34738)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.13)

## 1.17.12 (2026-07-01)

Updated to upstream OpenCode **1.17.12**:

### Core
### Bugfixes
- Enable adaptive thinking for Claude Sonnet 5.
- Prefer MCP content responses over structured output when both are present.
- Reconnect MCP servers after OAuth even if the server was disabled. (@MaxAnderson95)
- Request MCP refresh-token scope during OAuth.
- Show MCP OAuth completion errors instead of a generic failure.
- Refresh cached remote skills.
- Preserve skill resource paths.
- Pick better default small models across providers.
- Scope MCP auth status to each server URL.

### TUI
### Improvements
- Add a yolo mode to auto-approve permissions.
- Pass ServerAuth headers through external served TUI connections. (@OpeOginni)

### Desktop
### Improvements
- Autocomplete MCP resources in the composer.
- Add workspace controls when starting a new session.
- Show stored token and cost totals in the session context. (@OpeOginni)

### Bugfixes
- Autocomplete configured references in prompts.
- Restore the prompt cursor when the composer regains focus.
- Remember the last active desktop URL across restarts.
- Preserve the selected model when promoting a session. (@usrnk1)
- Keep session pages in sync during concurrent events.
- Support normal auth input prompts in the desktop connect-provider dialog. (@OpeOginni)
- Prevent hidden terminal tabs from hanging or resizing incorrectly.
- Re-enable auto-accept in session settings.
- Keep session tabs scoped to the correct server.
- Remember the selected home project and server.

### SDK
### Improvements
- Add a live event subscription stream.
- Add SDK access to active sessions.
- Restore session runtime operations such as event streaming, interrupts, and message lookup.
- Add paged durable session history.
- Add session permission request create and fetch endpoints.

### Bugfixes
- Preserve `V2Event` names in SSE streams.
- Wake embedded session execution after new prompts.
- Improve V2 runtime tool results and avoid duplicate model switch events.
- Resolve MIME types for prompt attachments sent by URI.

*(…release notes truncated — follow the link below for the full list)*

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.12)

## 1.17.11 (2026-06-26)

Updated to upstream OpenCode **1.17.11**:

### Core
### Improvements
- Add session snapshots and revert controls so you can roll a session back to an earlier message, including file changes.

### Bugfixes
- Always print the MCP OAuth URL so manual sign-in still works when opening the browser flow.

### Desktop
### Improvements
- Add Chrome-style tab cycle shortcuts with `mod+1` through `mod+9`.
- Add draggable tabs. (@arvsrn)
- Improve the empty home state when you have no sessions. (@arvsrn)
- Restyle the jump-to-latest button in the v2 session view. (@arvsrn)
- Improve the redesigned desktop layout, including better titlebar tabs and archived sessions. (@arvsrn)

### Bugfixes
- Keep prompt drafts attached to the correct project server.
- Restore consistent titlebar tab sizing and layout.
- Restore home actions when session lists are empty or still loading.
- Keep todo docks in place when switching between sessions.
- Automatically close tabs for sessions that no longer exist.
- Keep provider dialogs, prompt rollbacks, and async attachments tied to the session where they started.
- Clear late session notifications after you open the session.
- Remove the session loading stripe.

**Thank you to 2 community contributors:**
- @isaachuangGMICLOUD:
  - docs: add GMI Cloud provider entry to providers directory (#32914)
- @arvsrn:
  - feat(app): draggable tabs (#31364)
  - feat(app): ui improvements (#32438)
  - fix(app): update all v1 new-session icons (#32017)
  - feat(app): no sesssions empty state (#33315)
  - feat(app): restyle v2 jump-to-latest button (#33809)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.11)

## 1.17.10 (2026-06-25)

Updated to upstream OpenCode **1.17.10**:

### Core

### Improvements

- Added MCP server instructions to session context. (@Arcadi4)
- Added Opencode-managed provider integration support.
- Added MCP resource template listing.
- Added MCP resource read tools.
- Added a `--mini` CLI mode.

### Bugfixes

- Hid MCP resource template tools when access is denied.
- Prevented MCP resource tools from colliding when servers expose the same keys.
- Emitted skill base directories as filesystem paths instead of `file://` URLs. (@shyuan)
- Restored legacy MCP tool names for existing integrations.
- Restored v1 account config loading.
- Bound MCP OAuth callbacks to IPv4 loopback for better local auth reliability. (@he-yufeng)
- Preserved structured error details in surfaced failures.
- Fixed snapshots from subdirectories so they only include the right files and paths.
- Fixed ACP resource text sourcing on Windows and other cross-platform path cases.
- Preserved file source paths in ACP resource text.
- Waited for plugins before loading reference-backed config and system context.
- Hid `gpt-5.5-pro` when using Codex OAuth.

### TUI

### Improvements

- Added a configurable keybind to open the diff viewer.
- Added diff viewer support for comparing against the main branch.

### Bugfixes

- Prevented worker rejections from breaking the TUI process.

### Desktop

### Improvements

- Kept draft prompt state per tab.
- Added a new session progress indicator. (@arvsrn)
- Added mobile bottom navigation.
- Added collapsible server sections. (@arvsrn)
- Added server-aware session routes to keep same-session navigation separated across servers.

### Bugfixes

- Always applied safe-area insets.
- Made session navigation more stable and faster.
- Routed new sessions through tabs correctly.
- Cleared viewed session notifications reliably.
- Scoped drafts created from Home to the right server and project.
- Throttled directory tree loading.
- Persisted drafts and prompt state more reliably.
- Improved iOS PWA shell behavior.
- Refined the mobile session layout.
- Added the server button dropdown. (@arvsrn)
- Restored review line comments.
- Improved the mobile home layout.

### SDK

### Improvements

- Exposed provider integration IDs in the SDK.

### Extensions

### Improvements

- Added namespaced plugin hook APIs.
- Added the V2 plugin API for Effect and Promise plugins.

**Thank you to 6 community contributors:**
- @remorses:
  - feat(llm): add video and audio media support to Gemini protocol (#31889)
- @arvsrn:
  - feat(app): collapsible servers (#33384)
  - fix(app): add server button dropdown (#33358)
  - feat(app): new session progress indicator (#32662)
  - feat(app): update all components to use v2 tokens (#33598)
- @ReStranger:
  - fix: Skip bun version check for nix version (#33166)
- @he-yufeng:
  - fix(mcp): bind oauth callback to IPv4 loopback (#30022)
- @shyuan:
  - fix(skill): emit base directory as filesystem path, not file:// URL (#33580)
- @Arcadi4:
  - feat(mcp): append server instructions to context (#32490)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.10)

## 1.17.9 (2026-06-21)

Updated to upstream OpenCode **1.17.9**:

### Core

### Bugfixes

- Honor configured agent step limits by forcing a final text response instead of failing mid-run.
- Fix Devstral model detection when provider IDs use different casing. (@Robin1987China)
- Pass configured custom headers to Copilot model requests.

### Improvements

- Add `high` and `max` thinking variants for GLM-5.2 across supported providers. (@imranshaiedi-byte)
- Stop wrapping follow-up user messages in a steering reminder so prompt caching stays effective.

### TUI

### Bugfixes

- Only show the background subagent shortcut when the server supports it.

**Thank you to 4 community contributors:**
- @Grantmartin2002:
  - fix(core): fix command docs in customize-opencode skill (#32718)
- @Robin1987China:
  - fix(opencode): use toLowerCase for Devstral model detection (#33109)
- @kimnamu:
  - fix(experimental llm pkg): forward topK to Converse via additionalModelRequestFields (#33030)
- @imranshaiedi-byte:
  - feat(opencode): expose High/Max thinking variants for GLM-5.2 (#32446)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.9)

## 1.17.8 (2026-06-18)

Updated to upstream OpenCode **1.17.8**:

### Core
### Improvements
- Session timelines load much faster and avoid flicker or scroll jumps.

### Bugfixes
- OpenAI-compatible providers now accept MCP tool schemas that previously failed validation. (@jquense)
- Cloudflare AI Gateway now receives the configured API key correctly. (@keefetang)
- MCP tools without declared schema properties now work with providers that expect object properties.
- Long-running MCP tools now keep their timeout alive when they report progress. (@Nomadcxx)
- The MCP OAuth callback server now shuts down once authorization finishes or is cancelled.
- MCP tool failures now surface the server's error text instead of a generic failure.
- MCP OAuth error pages now escape provider error text correctly.

### Desktop
### Improvements
- Added a Home tab toggle so you can quickly switch between Home and your last tab.
- The new desktop file and folder picker is faster and easier to navigate in the v2 layout.

**Thank you to 3 community contributors:**
- @Nomadcxx:
  - fix(mcp): enable progress timeout resets (#32477)
- @keefetang:
  - fix(provider): pass apiKey to createUnified for Cloudflare AI Gateway (#32052)
- @jquense:
  - fix(opencode): sanitize OpenAI MCP tool schemas (#32489)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.8)

## 1.17.7 (2026-06-15)

Updated to upstream OpenCode **1.17.7**:

### Core

### Bugfixes

- Plugin client requests now reuse the active server instead of assuming the default local port.
- ACP shell tool calls now show the command and working directory from the start.
- Plugin-provided shell environment variables now apply to PTY sessions.

### Improvements

- MCP servers can now receive the current workspace as a client root.

### TUI

### Bugfixes

- MCP debug now uses the SDK's latest protocol version.

### Desktop

### Bugfixes

- The new session route now stays scoped to its own draft server, so prompts and state target the right workspace.

### SDK

### Improvements

- SDK clients now refresh model and provider availability when integrations change, and credential update and remove calls accept `location`.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.7)

## 1.17.6 (2026-06-14)

Updated to upstream OpenCode **1.17.6**:

### Core
### Bugfixes
- Improved MCP server compatibility by declaring OpenCode's supported client capabilities.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.6)

## 1.17.4 (2026-06-12)

Updated to upstream OpenCode **1.17.4**:

### Core

### Improvements

- Added `cwd` support for local MCP servers so they can start from a workspace-relative directory. (@Grantmartin2002)
- Added connector-based authentication flows and support for stored provider credentials.
- Added v2 API endpoints to create and fetch sessions, list session questions, and resolve the active location.
- File reads now return raw content with the correct content type for API and SDK clients.
- MCP server log notifications are now surfaced in opencode logs.

### Bugfixes

- Fixed Gemini tool schemas that used multi-type fields so compatible tools keep working. (@Killusions)
- Content-filtered model responses now surface as visible errors instead of failing silently. (@kkdawkins)
- Fixed MCP auth and debug requests dropping configured headers.
- Snapshot creation now reuses source Git objects to avoid long re-hashing delays on huge repos. (@dmtrKovalenko)
- Fixed MCP catalog request timeouts not applying when listing prompts, resources, or tools.

**Thank you to 5 community contributors:**
- @dmtrKovalenko:
  - fix(snapshot): reuse source git objects to avoid re-hashing huge repos (#31798)
- @tobwen:
  - fix(tui): preserve exit epilogue during scoped shutdown (#31805)
- @kkdawkins:
  - fix(opencode): surface content-filter finish reason as visible error (#31745)
- @Killusions:
  - fix(gemini): prevent gemini incompatibility with some tools (#31877)
- @Grantmartin2002:
  - feat(opencode): support cwd on local MCP servers (#30676)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.4)

## 1.17.3 (2026-06-11)

Updated to upstream OpenCode **1.17.3**:

Fixed issue with 1.17.2 desktop crashing

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.3)

## 1.17.0 (2026-06-10)

Updated to upstream OpenCode **1.17.0**:

### Core
### Improvements
- Faster file search across large projects with the new `fff`-backed search tools. (@dmtrKovalenko)
- Added `X-Session-Id` headers for proxy setups that need sticky routing. (@songchaow)
- Added Cohere North model support.
- Added `reasoning` as an interleaved field option for vLLM providers. (@delta9000)
- `mcp add` now works in non-interactive flows.
- `auth logout` now supports search when choosing an account.

### Bugfixes
- Improved MCP connection status messages so failures are easier to act on.
- Added Claude Fable reasoning support.
- MCP tool calls now receive abort signals, so cancellations stop more reliably.
- MCP catalogs now paginate correctly instead of truncating larger lists.
- OpenRouter reasoning variants now generate for all models. (@AnthonyMLau)
- Added MiniMax M3 thinking toggle support.
- Java multi-module Maven workspaces now resolve JDTLS from the topmost `pom.xml`. (@areyouok)
- MCP servers now respect advertised capabilities.
- Session lists now respect directory filters in workspace setups. (@rexdotsh)
- Sessions can recover once from provider context-overflow errors instead of failing immediately.
- Bedrock Mantle config now honors configured API key and region settings.

### TUI
### Improvements
- The session move flow now highlights project copies more clearly and keeps the current location selected.
- Project copies can now be deleted directly from the move dialog.

### Bugfixes
- New project copies are now bootstrapped before the TUI switches into them.
- Moving a session now injects a reminder about the new working directory.

### Desktop
### Improvements
- Added a help button to the tabs bar.
- Prompt drafts are preserved while you switch tabs.
- File attachments now open in the active project.
- App updates now stay responsive and persist across restarts.
- Added WSL-backed Desktop support and WSL server management on Windows.
- Improved the sessions list UI. (@arvsrn)
- Improved the servers UI. (@arvsrn)

### Bugfixes
- Updated Electron and fixed related panel layout issues.
- Fixed several WSL Desktop bugs. (@neriousy)
- Hidden agents no longer get cycled accidentally.
- MCP status now refreshes when the active directory changes.
- The Home screen now keeps a larger recent-session list with scrolling.

### SDK
### Improvements
- Large v2 tool outputs are now bounded and expose retained output paths for follow-up inspection.

**Thank you to 11 community contributors:**
- @rexdotsh:
  - fix(session): respect directory filter with workspaces (#30804)
- @arvsrn:
  - feat(app): improve servers UI (#30961)
  - feat(app): updates to project avatar (#30964)
  - feat(app): sessions list improvements (#30941)
- @dmtrKovalenko:
  - feat(opencode): fff search tools (#27802)
- @fancive:
  - docs: fix MCP header interpolation example to {env:VAR} (#31078)
- @robertDouglass:
  - fix(tui): sort connect providers alphabetically (#30891)
- @neriousy:
  - fix(desktop): few WSL bugs (#31095)
- @areyouok:
  - fix(lsp): resolve JDTLS root to topmost pom.xml in Java Maven multi-module projects (#28761)
- @remorses:
  - fix(session): merge per-call tool rules into session permission (#30529)
- @AnthonyMLau:
  - fix(opencode): generate reasoning variants for all OpenRouter models. (#30332)
- @delta9000:
  - feat: add "reasoning" as interleaved field option for vLLM providers (#30477)
- @songchaow:
  - feat: add X-Session-Id header for proxy cache routing affinity (#31511)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.17.0)

## 1.16.2 (2026-06-06)

Updated to upstream OpenCode **1.16.2**:

### Core

### Bugfixes

- Reasoning summaries now only run on providers that support them, avoiding GPT-5 request failures on compatible backends.
- Edit operations now refuse loose matches that could overwrite the wrong code or replace an existing file by mistake.
- Fixed Bedrock sessions hanging before a model response starts. (@alblez)

### Improvements

- Diff viewer now supports next and previous hunk navigation.
- Terminal themes now refresh after live terminal reloads without stale colors or broken highlighting.
- Running subagents can now be sent to the background so you can keep working.
- Sessions now persist system context updates during long-running conversations.
- Added Snowflake Cortex provider support. (@kameshsampath)

### TUI

### Bugfixes

- Fixed the external editor fallback so attach-mode sessions still open when the original project path is unavailable locally. (@pcadena-lila)
- Permission replies now route through the correct session directory.
- `/mo` now prefers the models command in slash autocomplete.
- Fixed crashes from malformed path or diff metadata in permission and session views.

### Desktop

### Bugfixes

- Fixed titlebar tab overflow clipping.
- Fixed overflowed titlebar tabs so scrolling and drag regions behave correctly.
- Improved tab closing and navigation so the next tab is selected more reliably.

### Improvements

- Improved multi-server desktop support with per-server home state and session tabs.

**Thank you to 5 community contributors:**
- @kameshsampath:
  - feat(core): add Snowflake Cortex provider (#29901)
- @pcadena-lila:
  - fix(tui): fall back to local cwd when editor spawns in attach mode (#30583)
- @weiconghe:
  - fix: use mapError instead of orDie for context snapshot decoding (#30905)
- @alblez:
  - fix(opencode): resolve Bedrock hang by using node build conditions (#30873)
- @jerome-benoit:
  - fix(workflows): retry nix-hashes compute-hash on transient failure (#30743)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.16.2)

## 1.16.0 (2026-06-05)

Updated to upstream OpenCode **1.16.0**:

### Core

### Improvements

- Added managed workspace cloning that keeps dirty and untracked files.
- Added moving sessions between workspaces and directories.
- Added proper OpenAI model support through AWS Bedrock.
- Added skill discovery and file-based agent loading.
- Updated GitHub Copilot usage tracking for token-based billing.
- Added `run --replay` for interactive session replay.
- Improved startup time. (@StarpTech)

### Bugfixes

- Added Vue syntax highlighting.
- Restored full ACP session replay when loading saved sessions. (@imnotlxy)
- Fixed shell cancellation races.
- Fixed SAP AI Core OpenAI reasoning variants. (@jerome-benoit)
- Fixed delegated tasks losing their selected reasoning variant.
- Fixed OpenAI websocket sessions getting stuck idle.
- Fixed Windows path normalization in migrated storage.
- Fixed prompt corruption when pasting near wide characters. (@dauphinYan)
- Fixed ACP cancel so it aborts the active run. (@smagnuso)
- Fixed SAP AI Core Anthropic Opus 4.7+ adaptive reasoning. (@jerome-benoit)

### TUI

### Improvements

- Improved the experimental session switcher.
- Truncated long sidebar file paths.

### Bugfixes

- Show a toast when the variant hotkey is used with no variants. (@ariane-emory)
- Routed question responses to the right session directory.
- Stopped the background task spinner from sticking.

### Desktop

### Improvements

- Added color themes. (@arvsrn)
- Show local server startup failures in the app.
- Added a thinking level selector for v2 prompts.
- Added a Servers tab in Settings.
- Added an update button. (@arvsrn)

### Bugfixes

- Fixed session review refresh and VCS diff caching.
- Hid update actions when desktop updates are unavailable.
- Fixed tab title truncation and close button placement.
- Show project sessions before path sync finishes. (@mhart)

### SDK

- Exposed session location data in v2 responses.

### Extensions

### Bugfixes

- GitHub now refuses to commit without an existing git author identity. (@ulises-jeremias)

**Thank you to 10 community contributors:**
- @jerome-benoit:
  - fix(opencode): support sap-ai-core anthropic opus 4.7+ adaptive reasoning (#29991)
  - fix(opencode): route SAP AI Core reasoning variants through modelParams (#30482)
- @mhart:
  - fix(app): show project sessions before path sync resolves (#30167)
- @smagnuso:
  - fix(acp): honor session/cancel by aborting the running turn (#30145)
- @dauphinYan:
  - fix(tui): prevent prompt corruption when pasting near wide characters (#29710)
- @arvsrn:
  - feat(app): v2 desktop UI improvements (#29689)
  - feat(app): polish home projects list UI (#30436)
  - feat(app): polish select-v2 component (#30446)
  - feat(app): new update button  (#30460)
  - feat(app): color themes (#30824)
- @StarpTech:
  - refactor(opencode): improve startup time by 38% (#30453)
- @ulises-jeremias:
  - fix(github): enforce existing git author identity (#30507)
  - fix(opencode): fallback to sh for curl upgrade (#30499)
- @ariane-emory:
  - fix(tui): show toast when variant_list keybind used with no variants (#30724)
- @imnotlxy:
  - fix(opencode): `ACP.loadSession` should replay all messages (#30761)
- @colinhacks:
  - fix: bump @openrouter/ai-sdk-provider to 2.9.0 (#30800)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.16.0)

## 1.15.13 (2026-05-31)

Updated to upstream OpenCode **1.15.13**:

### Core

### Bugfixes

- Gateway Anthropic Opus 4.7+ adaptive reasoning now keeps summarized thinking instead of returning empty thinking blocks.

### Improvements

- Sessions can now store custom metadata through the API and SDK. (@shantur)
- Config now loads from the opened location upward, so directory-specific settings and provider policies apply more predictably.

### TUI

### Bugfixes

- Wrapped inline tool rows now stay aligned, and failed inline tools can expand their error details in place.

**Thank you to 1 community contributor:**
- @shantur:
  - feat(core): add session metadata support (#23068)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.15.13)

## pr-29948-screenshots (2026-05-30)

- Update to upstream pr-29948-screenshots
- Upstream release notes: https://github.com/anomalyco/opencode/releases

## 1.15.12 (2026-05-29)

Updated to upstream OpenCode **1.15.12**:

### Core
### Improvements
- ACP integrations can now send prompts, slash commands, and usage updates through `acp-next`
- Added WebSocket transport for OpenAI responses on supported channels (set OPENCODE_EXPERIMENTAL_WEBSOCKETS=true)

### Bugfixes
- Enabled adaptive reasoning controls for Anthropic Opus 4.7+ models
- Allowed colons in passwords (@neriousy)
- Sped up warm `acp-next` model and config switches
- Improved first-session `acp-next` startup time
- Kept OpenAI WebSocket response timeouts active
- Retried failed OpenAI WebSocket streams before falling back
- Handled `acp-next` permission prompts correctly
- Used the persisted session directory for existing-session requests
- Forwarded remote workspace request bodies correctly
- Supported custom base URLs for OpenAI WebSocket responses (@Tarquinen)

### TUI
### Improvements
- Added a workspace management dialog

### Bugfixes
- Kept session navigation working while prompt modes are open
- Restored the thinking spinner
- Surfaced subagent retry status
- Fixed opening editors from non-Git project paths (@OpeOginni)

### Desktop
### Improvements
- Added a setting to switch tab layouts

### Bugfixes
- Improved the home empty state and fixed V2 font usage
- Fixed tab close buttons not showing reliably

**Thank you to 5 community contributors:**
- @OpeOginni:
  - fix(tui): handle non-git project paths when opening editor (#29180)
- @gotjoshua:
  - docs: fix ts error in math examples (#18244)
- @Tarquinen:
  - fix(openai): support websocket custom base URLs (#29636)
- @24KaratAu:
  - docs: fix grammar in config.mdx (#29683)
- @neriousy:
  - fix(core): allow colons inside passwords (#29576)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.15.12)

## 1.15.11 (2026-05-27)

Updated to upstream OpenCode **1.15.11**:

### Core
### Improvements
- Added `headerTimeout` config for provider requests, with a 10s default for default OpenAI setups.
- Experimental background agents now push updates without polling.
- You can now set only `modalities.input` or `modalities.output` in config. (@robposch)
- Remote-backed projects now resolve a stable project identity.

### Bugfixes
- Dynamically added MCP servers now disconnect cleanly when removed.
- DigitalOcean inference now uses your OAuth token directly instead of creating a MAK. (@Spherrrical)
- Config loading now falls back cleanly when user info is unavailable.
- Fixed Google tool calling after the upstream tool ID regression.
- Experimental flags can now override the umbrella experimental flag.
- Resumed sessions no longer continue orphaned interrupted tools. (@edevil)
- OpenAI reasoning summaries now render as separate blocks.
- Updated Google Vertex support for reasoning signatures.
- The shell tool now advertises your configured timeout to the model.

### TUI
### Improvements
- Made the prompt resize with terminal width and added prompt size config. (@bjschafer)

### Bugfixes
- Accelerated diff viewer scrolling.
- External editors now open from the worktree directory when available.

### Desktop
### Improvements
- Refined the Desktop v2 home screen, prompt, status popover, and session controls.

### Bugfixes
- Fixed V2 titlebar errors when a session sync cache was deleted. (@Eric-Guo)
- Web deployments no longer run desktop health checks.
- Duplicate server connections are now merged in the server list.
- Stabilized virtualized session timeline interactions.
- Fixed the white flash when restoring the desktop window.

### Extensions
### Improvements
- Added a `dispose` hook for plugins.

### Bugfixes
- Fixed Codex plugin requests to send the expected session ID header.

**Thank you to 7 community contributors:**
- @jerome-benoit:
  - fix(nix): re-inherit patches in desktop, ad-hoc sign .app on darwin (#27869)
- @edevil:
  - fix(session): exclude orphaned interrupted tools from run-loop continuation (#26178)
- @bjschafer:
  - feat(tui): make prompt size responsive and configurable (#28255)
- @robposch:
  - tweak (config): make modalities input/output fields optional so that u can specify one without both being required  (#29268)
- @Eric-Guo:
  - fix(app): handle deleted session sync cache in V2 titlebar (#29328)
- @StarpTech:
  - docs(web): update LSP docs wording (#29435)
  - docs: add tip to lsp section (#29444)
- @Spherrrical:
  - fix(digitalocean): use OAuth token directly for inference instead of creating MAK (#28897)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.15.11)

## 1.15.10 (2026-05-24)

Updated to upstream OpenCode **1.15.10**:

### Desktop
### Bugfixes
- Restored the legacy production desktop flows for opening projects and starting sessions.

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.15.10)

## 1.15.5 (2026-05-19)

Updated to upstream OpenCode **1.15.5**:

### Core

### Improvements

- Preview the native OpenAI runtime path behind an experimental flag
- Add `--replay` and `--replay-limit` to show recent history when resuming interactive runs

### Bugfixes

- Fix plugin tools using `ask` so tool calls complete correctly
- Reduce missed `/event` updates caused by a subscription race
- Sort the v2 session list by most recently updated

### TUI

### Improvements

- Refresh the prompt layout after pasting content

### Bugfixes

- Keep file references scoped to the current workspace
- Preserve pasted prompt content when copying
- Collapse very long tool output lines to keep the layout readable
- Use a higher-contrast paste summary badge color in some themes (@kagura-agent)

### Desktop

### Improvements

- Allow desktop notifications from the renderer
- Show free-limit and usage-exceeded dialogs in Desktop
- Speed up large session timelines

### Bugfixes

- Fix question dock overflow and message layout clipping
- Hide the prompt placeholder when the input only contains whitespace (@ShrootBuck)
- Sync the PWA status bar color with the active theme (@heimoshuiyu)
- Install the newest available desktop update instead of reusing a stale download

**Thank you to 4 community contributors:**
- @heimoshuiyu:
  - fix: sync PWA status bar theme-color with app color scheme (#28006)
- @ShrootBuck:
  - fix(app): hide prompt placeholder for whitespace input (#28101)
- @kagura-agent:
  - fix(tui): use contrast-aware foreground for paste summary badge (#27969)
- @SpiritChen51:
  - fix(ui): fallback to execCommand for clipboard copy when navigator.clipboard fails (#27993)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.15.5)

## 1.14.48 (2026-05-12)

Updated to upstream OpenCode **1.14.48**:

### Core
### Improvements
- Preserve original image attachments instead of resizing them before sending them to the model

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.14.48)

## 1.14.31 (2026-05-01)

Updated to upstream OpenCode **1.14.31**:

### Core
- Azure setup now prompts for the resource name when needed and saves it with the API key.
- Task child sessions now preserve parent `external_dir` and deny permissions. (@remorses)
- Invalid remote MCP URLs now fail with a clear error instead of breaking setup.

### Desktop
- Restoring saved messages no longer crashes the app when a model is missing.

**Thank you to 1 community contributor:**
- @remorses:
  - fix(opencode): preserve `external_dir` and `deny` parent permissions in task child sessions (#23290)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.14.31)

## 1.14.28 (2026-04-27)

Updated to upstream OpenCode **1.14.28**:

### Core

- Fixed issue with `opencode upgrade` failing for bun installs unless in a directory with package.json

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.14.28)

## 1.14.25 (2026-04-25)

Updated to upstream OpenCode **1.14.25**:

### Core

- Fixed permission config preserving rule order and exposes full IntelliSense for tool permission keys
- LSP permission prompts now include request details like the operation, file, and cursor position
- Shell commands keep the correct working directory after login shell startup files run
- Added Roslyn LSP support for Razor, `.cshtml`, and C# script files
- GPT-5.5 with OpenAI OAuth now uses the correct context limits to avoid compaction issues

**Thank you to 2 community contributors:**
- @altendky:
  - fix(opencode): clarify git amend condition to require verifying commit landed (#19937)
- @b0o:
  - fix(build): add prettier to devDependencies (#23255)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.14.25)

## 1.14.24 (2026-04-25)

Updated to upstream OpenCode **1.14.24**:

### Core
- Fixed DeepSeek assistant messages so reasoning is always included, avoiding provider formatting failures.
- Fixed inherited model configs so interleaved-capability models keep working when that field falls back to an existing model. (@07akioni)
- Added an experimental HTTP API endpoint for MCP server status.
- Added experimental HTTP API endpoints to list files, read file contents, and check project file status.

**Thank you to 1 community contributor:**
- @07akioni:
  - fix: use existingModel as fallback for interleaved field (#24172)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.14.24)

## 1.4.3 (12-04-2026)

- Minor bugs fixed

## 1.4.3

- Initial release
- Based on opencode v1.4.3
- Web UI with HA ingress support
- Configurable workspace directory
- Server password authentication
- Custom environment variables support

### Upstream OpenCode 1.4.3

### Core

- Fixed `agent create` for OpenAI accounts authenticated with OAuth.
- Interrupted Bash commands now keep their final output and truncation details instead of ending as aborted.
- Added fast mode variants for supported Claude and GPT models.

### TUI

- Restored the hidden session scrollbar as the default.

### Extensions

- Added configurable OAuth redirect URIs for remote MCP servers. (@egze)

**Thank you to 2 community contributors:**
- @egze:
  - feat(mcp): add OAuth redirect URI configuration for MCP servers (#21385)
- @simonklee:
  - opencode: lazy-load top-level CLI commands
  - Revert "opencode: lazy-load top-level CLI commands" (#21726)

[Full release notes](https://github.com/anomalyco/opencode/releases/tag/v1.4.3)
