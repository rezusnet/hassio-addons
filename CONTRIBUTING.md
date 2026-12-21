# Contributing

Thank you for your interest in contributing to rezusnet/hassio-addons!

**Start here: [Development Setup](https://github.com/rezusnet/hassio-addons/wiki/Development-Setup)** on the wiki — the single entrypoint covering the full path for adding an existing application as an add-on (integration pattern → scaffold → features → autoupdate recipe → lint → merge). The extensive development documentation lives in the **[repository wiki](https://github.com/rezusnet/hassio-addons/wiki)**; this file is the quick reference.

## Documentation map

| Guide                                                                       | Wiki page                                                                                                     |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Add or modify an add-on (workflow, lint, build, merge)                      | [Development Setup](https://github.com/rezusnet/hassio-addons/wiki/Development-Setup)                         |
| Required file set per add-on, README/DOCS/icon rules                        | [Add-on Structure](https://github.com/rezusnet/hassio-addons/wiki/Add-on-Structure)                           |
| `config.yaml` fields and consistency rules                                  | [Add-on Manifest Reference](https://github.com/rezusnet/hassio-addons/wiki/Add-on-Manifest-Reference)         |
| `build.json` + the 6-section Dockerfile template                            | [Dockerfile Pattern](https://github.com/rezusnet/hassio-addons/wiki/Dockerfile-Pattern)                       |
| Startup scripts, `ha_entrypoint.sh` PID-1 model, template modules, AppArmor | [Startup Scripts and Templates](https://github.com/rezusnet/hassio-addons/wiki/Startup-Scripts-and-Templates) |
| `updater.json` schema, tag strategies, version bumping (`build_suffix`)     | [Updater Pipeline](https://github.com/rezusnet/hassio-addons/wiki/Updater-Pipeline)                           |
| Builder/lint/updater workflows                                              | [CI Workflows](https://github.com/rezusnet/hassio-addons/wiki/CI-Workflows)                                   |
| Current Home Assistant add-on patterns checklist                            | [Home Assistant Patterns](https://github.com/rezusnet/hassio-addons/wiki/Home-Assistant-Patterns)             |

## Development workflow (short version)

1. **Plan** — open or find an issue describing the add-on (upstream image, ports, options).
2. **Branch** — `git checkout -b add-<addon-name>` from `master`.
3. **Implement** — follow the [file manifest](https://github.com/rezusnet/hassio-addons/wiki/Add-on-Structure) and the jellyfin add-on as the canonical LSIO reference.
4. **Lint** — `shellcheck`, `shfmt -i 4 -ci -bn -sr`, `hadolint`, `prettier` (JSON/YAML 2-space, padded Markdown tables), `gitleaks`.
5. **Build test** — the PR workflow test-builds the image (native runner architecture, no push); bump the version if users should receive the change (see [Updater Pipeline](https://github.com/rezusnet/hassio-addons/wiki/Updater-Pipeline)).
6. **Merge** — the builder publishes multi-arch images to `ghcr.io/rezusnet/<addon>-{arch}` and updates the changelog.
7. **Verify** — install from the add-on store; check start, UI, options, health check.

## Commit convention

- Descriptive commit messages, one add-on per commit preferred.
- `[nobuild]` prefix skips CI builds (reserved for the CI bot).
- Changes flow through PRs — never push directly to `master`.

## Questions

- Bug or feature: [open an issue](https://github.com/rezusnet/hassio-addons/issues).
- Development questions: start from the [wiki Home](https://github.com/rezusnet/hassio-addons/wiki).
