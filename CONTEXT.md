# hassio-addons

The Home Assistant add-on repository: 26 add-ons packaged from upstream applications, with a shared CI pipeline (lint, build, updater) and the long-form documentation in the wiki.

## Language

**Add-on**:
A directory at the repository root holding one Home Assistant application package (manifest, Dockerfile, rootfs, docs).
_Avoid_: app (except when quoting Home Assistant's own "apps" rename), package, plugin

**Manifest**:
The add-on's `config.yaml` — the file the Home Assistant Supervisor reads to install, configure and expose the add-on.
_Avoid_: config file, app.yaml

**Manifest reader**:
The shared module that turns an add-on directory into a normalised view of its manifest (`scripts/addon.py`).

**Supervisor contract**:
The module holding every Home Assistant / Supervisor fact the repository's tooling relies on: accepted values, defaults, deprecated names, in-container mapping paths, version floor (`scripts/supervisor.py`).
_Avoid_: HA constants, supervisor definitions

**Volume mapping**:
One entry of the manifest's `map` list, in the Supervisor's normalised form `{type, read_only, path}`; the manifest may spell it as `type`, `type:rw` or `type:ro`.
_Avoid_: mount, folder mapping

**Template modules**:
Shell scripts in `.templates/` shared by add-on images (banner, entrypoint, bashio, mounts, and the runtime module `ha_common.sh`).

**Runtime module**:
`.templates/ha_common.sh` — the add-on's Home Assistant runtime integration (option/env export to the s6 environment and `/run/ha.env`, `env_vars`, `TZ`, secret persistence, required-option checks); `ha_entrypoint.sh` sources it before cont-init.

**Updater**:
`.github/scripts/updater.sh` — the nightly job that bumps `updater.json`, `config.yaml`, `build.json` and `CHANGELOG.md` from upstream releases.

**Tag policy**:
The rules deciding whether an upstream tag is an acceptable release and what version it denotes (`.github/scripts/tag_policy.py`; the updater owns the I/O, the module owns the rules).
_Avoid_: version filter, prerelease filter

**Repo lint**:
The module of add-on rules (manifest fields, icon, changelog, translations coverage) that CI and contributors run.

**Container harness**:
The CI-only module that starts a built add-on in Docker (files injected with `docker cp`; `/data` and the mapped volumes are anonymous volumes), waits for the health endpoint the image declares (`HEALTH_PORT`/`HEALTH_URL`), asserts its **Volume mappings** exist inside the container and prints diagnostics. Two variants: **smoke test** (PR, lenient) and **integration test** (builder, strict). Strict requires a health answer only when the image declares `HEALTH_PORT`; add-ons whose default options cannot boot the app (**requires configuration**: mastodon, bookorbit) and the known-unverified `qbittorrent` health endpoint pass strict with a warning.

**Staging**:
Copying the template modules into an add-on directory so its Dockerfile build context is complete.

## Relationships

- An **Add-on** has exactly one **Manifest**; the **Manifest reader** is the only module that parses it, and it reads every Home Assistant fact from the **Supervisor contract**.
- A **Manifest** declares zero or more **Volume mappings**, each with a Supervisor mapping type.
- **Template modules** reach an add-on image either through **Staging** or by build-time fetch (`ha_automodules.sh`).
- The **Container harness** starts one built image using the **Manifest reader**'s view of ports, capabilities and **Volume mappings**.
- The **Updater** applies the **Tag policy** to decide whether to bump an **Add-on**; **Repo lint** runs the same acceptance rules over the repository.

## Example dialogue

> **Dev:** "The **manifest reader** hands back `map` entries as objects — where did `read_only` come from?"
> **Domain expert:** "That is the Supervisor's own normalisation: a bare `share` string is a read-only **volume mapping**, `share:rw` is writable. Our reader must not invent a second vocabulary."
>
> **Dev:** "And why does **repo lint** not just read `config.yaml` again?"
> **Domain expert:** "Because the **Manifest reader** is the single seam — if it grows a field, **repo lint**, the **Updater** and the **Container harness** all see it."
