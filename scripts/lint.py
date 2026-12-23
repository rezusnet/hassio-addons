#!/usr/bin/env python3
"""Repo lint -- the add-on rules CI and contributors run.

One module owns the repository's add-on rules (manifest consistency, map
types, translations coverage, icon, changelog, Dockerfile template
references, build/updater metadata, AppArmor profile naming, plus the
diff-based "build-affecting change needs a version bump and a changelog
entry" rule). The Home Assistant facts come from ``scripts/supervisor.py``;
the manifest itself is read through ``scripts/addon.py``.

CLI::

    python3 scripts/lint.py [addon ...] [--repo .] [--format text|github]
    python3 scripts/lint.py --changed BASE [--head HEAD] [--format github]

Exit code 0 when there are no errors (warnings do not fail the run).
"""

from __future__ import annotations

import argparse
import json
import re
import struct
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

try:  # imported as a package (tests, other scripts)
    from scripts import addon as reader
    from scripts import supervisor as ha
except ModuleNotFoundError:  # executed directly: python3 scripts/lint.py
    import addon as reader  # type: ignore[no-redef]
    import supervisor as ha  # type: ignore[no-redef]

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Template modules staged into an add-on build context (see CONTEXT.md: Staging).
TEMPLATE_FILES = frozenset(
    {
        "ha_automodules.sh",
        "ha_autoapps.sh",
        "ha_entrypoint.sh",
        "bashio-standalone.sh",
        "ha_lsio.sh",
    }
)

UPDATER_TAG_STRATEGIES = (
    "lsio-latest",
    "lsio-pinned",
    "direct",
    "suffix",
    "dockerfile",
)
UPDATER_SOURCES = ("github", "github_tags", "dockerhub")

COPY_INSTRUCTION = re.compile(r"^\s*COPY\s+(?P<flags>(?:--\S+\s+)*)(?P<src>\S+)\s+\S+")


@dataclass(frozen=True)
class Finding:
    """One lint finding for an add-on."""

    addon: str
    level: str
    rule: str
    message: str
    file: str

    def format_text(self) -> str:
        """Human-readable one-line form."""
        return f"{self.file}: {self.level} [{self.rule}] {self.message}"

    def format_github(self) -> str:
        """GitHub Actions annotation form."""
        return f"::{self.level} file={self.file}::{self.message} [{self.rule}]"


def _schema_is_optional(schema_type: Any) -> bool:
    """Return True when a schema type string marks the key optional (``type?``)."""
    return isinstance(schema_type, str) and schema_type.strip().endswith("?")


def _version_at_least(value: str | None, floor: str) -> bool:
    """Compare dotted version strings numerically (``2026.7.0`` >= ``2026.7``)."""

    def parts(text: str | None) -> tuple[int, ...]:
        numbers = [int(part) for part in re.findall(r"\d+", text or "")]
        return tuple(numbers[:3]) + (0,) * max(0, 3 - len(numbers))

    return parts(value) >= parts(floor)


def _check_manifest(addon: reader.Addon, name: str, findings: list[Finding]) -> None:
    config_path = str(addon.config_file)

    def error(rule: str, message: str) -> None:
        findings.append(Finding(name, "error", rule, message, config_path))

    for field in ha.REQUIRED_FIELDS:
        value = addon.arch if field == "arch" else addon.raw.get(field)
        if not value:
            error("manifest", f"missing required field '{field}'")

    if addon.slug:
        if not ha.SLUG_PATTERN.match(addon.slug):
            error(
                "slug", f"slug '{addon.slug}' does not match {ha.SLUG_PATTERN.pattern}"
            )
        if addon.slug != name:
            error("slug", f"slug '{addon.slug}' differs from directory name '{name}'")

    if addon.arch and not set(addon.arch) <= set(ha.ARCH_SUPPORTED):
        unsupported = sorted(set(addon.arch) - set(ha.ARCH_SUPPORTED))
        error("arch", f"unsupported architecture(s): {', '.join(unsupported)}")

    if not addon.image or "{arch}" not in addon.image:
        error("image", "image must contain the {arch} placeholder")

    schema = addon.schema
    if isinstance(schema, dict):
        if bool(addon.options) != bool(schema):
            error("schema", "options and schema must be defined together")
        for key in sorted(set(addon.options) - set(schema)):
            error("schema", f"option '{key}' is missing from schema")
        for key, schema_type in schema.items():
            if key not in addon.options and not _schema_is_optional(schema_type):
                error("schema", f"schema key '{key}' needs a default in options")

    for key in addon.ports:
        if not ha.PORT_PATTERN.match(str(key)):
            error(
                "ports",
                f"invalid port key '{key}' (expected <port>/tcp or <port>/udp)",
            )
    for key in addon.ports_description:
        if key not in addon.ports:
            error("ports", f"ports_description key '{key}' is not in ports")

    uses_app_map = False
    for entry in addon.raw.get("map") or []:
        volume = ha.parse_volume(entry)
        if volume is None:
            error("map", f"invalid map entry {entry!r}")
            continue
        mapping_type = volume["type"]
        if ha.is_legacy_map_type(mapping_type):
            replacement = ha.MAP_TYPE_REPLACEMENTS.get(mapping_type, "")
            error(
                "map",
                f"legacy map type '{mapping_type}' — use '{replacement}'",
            )
        elif not ha.is_known_map_type(mapping_type):
            error("map", f"unknown map type '{mapping_type}'")
        if mapping_type in ha.APP_MAP_TYPES:
            uses_app_map = True

    if uses_app_map and not _version_at_least(
        addon.homeassistant, ha.APP_MAP_HOMEASSISTANT_FLOOR
    ):
        error(
            "homeassistant",
            f"app_* map types need homeassistant >= {ha.APP_MAP_HOMEASSISTANT_FLOOR} "
            f"(found {addon.homeassistant or 'none'})",
        )


def _check_translations(
    addon_dir: Path, addon: reader.Addon, name: str, findings: list[Finding]
) -> None:
    translations = addon_dir / "translations" / "en.yaml"

    def error(message: str) -> None:
        findings.append(
            Finding(name, "error", "translations", message, str(translations))
        )

    if not translations.is_file():
        error("translations/en.yaml is missing")
        return
    try:
        data = yaml.safe_load(translations.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as error_obj:
        error(f"cannot parse translations/en.yaml: {error_obj}")
        return
    if not isinstance(data, dict):
        error("translations/en.yaml must be a mapping")
        return

    extra_keys = sorted(set(data) - set(ha.TRANSLATION_TOP_LEVEL))
    if extra_keys:
        error(f"unknown top-level key(s): {', '.join(extra_keys)}")

    schema = addon.schema
    configuration = data.get("configuration") or {}
    if not isinstance(configuration, dict):
        error("configuration must be a mapping")
    else:
        if isinstance(schema, dict) and set(configuration) != set(schema):
            missing = sorted(set(schema) - set(configuration))
            extra = sorted(set(configuration) - set(schema))
            if missing:
                error(f"configuration keys missing: {', '.join(missing)}")
            if extra:
                error(f"configuration keys not in schema: {', '.join(extra)}")
        for key, entry in configuration.items():
            if not isinstance(entry, dict) or not entry.get("name"):
                error(f"configuration.{key} needs a name")
                continue
            if "description" in entry and not isinstance(entry["description"], str):
                error(f"configuration.{key}.description must be a string")
            fields = entry.get("fields")
            if fields is not None and not isinstance(fields, dict):
                error(f"configuration.{key}.fields must be a mapping")

    network = data.get("network") or {}
    if not isinstance(network, dict):
        error("network must be a mapping")
    elif set(network) != set(addon.ports):
        missing = sorted(set(addon.ports) - set(network))
        extra = sorted(set(network) - set(addon.ports))
        if missing:
            error(f"network keys missing: {', '.join(str(k) for k in missing)}")
        if extra:
            error(f"network keys not in ports: {', '.join(str(k) for k in extra)}")


def _check_icon(addon_dir: Path, name: str, findings: list[Finding]) -> None:
    icon = addon_dir / "icon.png"

    def error(message: str) -> None:
        findings.append(Finding(name, "error", "icon", message, str(icon)))

    if not icon.is_file():
        error("icon.png is missing")
        return
    data = icon.read_bytes()
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        error("icon.png is not a valid PNG (SVG does not render in the HA frontend)")
        return
    width, height = struct.unpack(">II", data[16:24])
    if width != height:
        error(f"icon.png must be square, got {width}x{height}")
    if width < 128:
        error(f"icon.png must be at least 128x128, got {width}x{height}")


def _check_changelog(
    addon_dir: Path, addon: reader.Addon, name: str, findings: list[Finding]
) -> None:
    changelog = addon_dir / "CHANGELOG.md"

    def error(message: str) -> None:
        findings.append(Finding(name, "error", "changelog", message, str(changelog)))

    if not changelog.is_file():
        error("CHANGELOG.md is missing")
        return
    if not addon.version:
        return
    pattern = rf"^## {re.escape(addon.version)}(\s|$)"
    if not re.search(pattern, changelog.read_text(encoding="utf-8"), re.MULTILINE):
        error(
            f"CHANGELOG.md has no entry '## {addon.version}' "
            "(entries embed upstream release notes verbatim)"
        )


def _check_dockerfile(
    addon_dir: Path, repo_root: Path, name: str, findings: list[Finding]
) -> None:
    dockerfile = addon_dir / "Dockerfile"
    if not dockerfile.is_file():
        findings.append(
            Finding(
                name, "error", "dockerfile", "Dockerfile is missing", str(dockerfile)
            )
        )
        return
    templates_dir = repo_root / ".templates"
    for lineno, line in enumerate(
        dockerfile.read_text(encoding="utf-8").splitlines(), 1
    ):
        match = COPY_INSTRUCTION.match(line)
        if match is None:
            continue
        flags = match.group("flags") or ""
        source = Path(match.group("src")).name
        is_template = source in TEMPLATE_FILES or source.startswith("ha_")
        if "--from=templates" in flags:
            if not (templates_dir / source).is_file():
                findings.append(
                    Finding(
                        name,
                        "error",
                        "dockerfile",
                        f"line {lineno}: template '{source}' is not in .templates/",
                        str(dockerfile),
                    )
                )
        elif is_template:
            findings.append(
                Finding(
                    name,
                    "error",
                    "dockerfile",
                    f"line {lineno}: template '{source}' must be copied with "
                    "--from=templates",
                    str(dockerfile),
                )
            )


def _check_build_file(
    addon_dir: Path, addon: reader.Addon, name: str, findings: list[Finding]
) -> None:
    build_file = reader.find_build_file(addon_dir)
    if build_file is None:
        findings.append(
            Finding(
                name,
                "error",
                "build",
                "build.json is missing",
                str(addon_dir / "build.json"),
            )
        )
        return
    missing_arch = [arch for arch in addon.arch if addon.build_from_for(arch) is None]
    if missing_arch:
        findings.append(
            Finding(
                name,
                "error",
                "build",
                f"build.json build_from does not cover: {', '.join(missing_arch)}",
                str(build_file),
            )
        )


def _check_updater_file(addon_dir: Path, name: str, findings: list[Finding]) -> None:
    updater_file = addon_dir / "updater.json"

    def error(message: str) -> None:
        findings.append(Finding(name, "error", "updater", message, str(updater_file)))

    if not updater_file.is_file():
        error("updater.json is missing")
        return
    try:
        updater = json.loads(updater_file.read_text(encoding="utf-8"))
    except ValueError as error_obj:
        error(f"cannot parse updater.json: {error_obj}")
        return
    if not isinstance(updater, dict):
        error("updater.json must be an object")
        return
    if updater.get("slug") != name:
        error(f"updater.json slug '{updater.get('slug')}' differs from directory name")
    if updater.get("tag_strategy") not in UPDATER_TAG_STRATEGIES:
        error(
            f"updater.json tag_strategy '{updater.get('tag_strategy')}' is not one of "
            f"{', '.join(UPDATER_TAG_STRATEGIES)}"
        )
    if updater.get("source", "github") not in UPDATER_SOURCES:
        error(
            f"updater.json source '{updater.get('source')}' is not one of "
            f"{', '.join(UPDATER_SOURCES)}"
        )
    if not str(updater.get("upstream_repo") or "").strip():
        error("updater.json has no upstream_repo")


def _check_apparmor(addon_dir: Path, name: str, findings: list[Finding]) -> None:
    apparmor = addon_dir / "apparmor.txt"
    if not apparmor.is_file():
        return
    profiles = []
    for line in apparmor.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("profile "):
            parts = stripped.split()
            if len(parts) > 1:
                profiles.append(parts[1])
    if profiles != [name]:
        findings.append(
            Finding(
                name,
                "error",
                "apparmor",
                f"AppArmor profile name(s) {profiles} must be '{name}'",
                str(apparmor),
            )
        )


def _check_warnings(
    addon_dir: Path, addon: reader.Addon, name: str, findings: list[Finding]
) -> None:
    config_path = str(addon.config_file)

    for advisory in addon.warnings:
        if advisory.startswith("legacy map type"):
            continue  # reported as an error by _check_manifest
        findings.append(Finding(name, "warning", "advisory", advisory, config_path))

    if addon.host_network and addon.ports:
        findings.append(
            Finding(
                name,
                "warning",
                "ports",
                "host_network is enabled: ports/ports_description are ignored",
                config_path,
            )
        )
    if addon.ingress and addon.raw.get("ingress_port") == 0:
        findings.append(
            Finding(
                name,
                "warning",
                "ingress",
                "ingress_port is 0 — the Supervisor cannot route ingress to port 0",
                config_path,
            )
        )

    docs = addon_dir / "DOCS.md"
    if not docs.is_file():
        findings.append(
            Finding(name, "warning", "docs", "DOCS.md is missing", str(docs))
        )
        return
    if isinstance(addon.schema, dict):
        text = docs.read_text(encoding="utf-8")
        for key in addon.schema:
            if key not in text:
                findings.append(
                    Finding(
                        name,
                        "warning",
                        "docs",
                        f"option '{key}' is not mentioned in DOCS.md",
                        str(docs),
                    )
                )


def lint_addon(addon_dir: Path, repo_root: Path) -> list[Finding]:
    """Run every per-add-on rule over one add-on directory."""
    name = addon_dir.name
    findings: list[Finding] = []
    try:
        addon = reader.load(addon_dir)
    except reader.ManifestError as error_obj:
        findings.append(
            Finding(name, "error", "manifest", str(error_obj), str(addon_dir))
        )
        return findings

    _check_manifest(addon, name, findings)
    _check_translations(addon_dir, addon, name, findings)
    _check_icon(addon_dir, name, findings)
    _check_changelog(addon_dir, addon, name, findings)
    _check_dockerfile(addon_dir, repo_root, name, findings)
    _check_build_file(addon_dir, addon, name, findings)
    _check_updater_file(addon_dir, name, findings)
    _check_apparmor(addon_dir, name, findings)
    _check_warnings(addon_dir, addon, name, findings)
    return findings


def lint_changed(
    repo_root: Path, base: str | None, head: str = "HEAD"
) -> list[Finding]:
    """Lint add-ons touched since ``base`` plus the diff-based change rules."""
    findings: list[Finding] = []
    changed_files = set(reader.changed_paths(repo_root, base, head))
    known = {path.name: path for path in reader.discover(repo_root)}
    touched = sorted({path.split("/")[0] for path in changed_files} & set(known))

    for name in touched:
        findings.extend(lint_addon(known[name], repo_root))

    for name in reader.changed(repo_root, base, head):
        if name not in known:
            continue
        try:
            current = reader.load(known[name])
        except reader.ManifestError:
            continue
        if f"{name}/CHANGELOG.md" not in changed_files:
            findings.append(
                Finding(
                    name,
                    "error",
                    "changelog",
                    "CHANGELOG.md was not updated for a build-affecting change",
                    str(known[name] / "CHANGELOG.md"),
                )
            )
        previous = None
        if base:
            try:
                previous = reader.load_revision(repo_root, base, name)
            except reader.ManifestError:
                previous = None
        if previous is not None and previous.version == current.version:
            findings.append(
                Finding(
                    name,
                    "error",
                    "version",
                    "build-affecting change without a version bump "
                    f"(still {current.version})",
                    str(current.config_file),
                )
            )
    return findings


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Repo lint for hassio-addons")
    parser.add_argument("addons", nargs="*", help="add-on directories (default: all)")
    parser.add_argument("--repo", default=".", help="repository root")
    parser.add_argument(
        "--changed", metavar="BASE", help="lint add-ons changed since BASE"
    )
    parser.add_argument("--head", default="HEAD")
    parser.add_argument(
        "--format", choices=("text", "github"), default="text", help="output format"
    )
    args = parser.parse_args(argv)

    repo_root = Path(args.repo)
    if args.changed is not None:
        if args.addons:
            parser.error("--changed cannot be combined with add-on arguments")
        findings = lint_changed(repo_root, args.changed, args.head)
    else:
        if args.addons:
            addon_dirs = [Path(addon) for addon in args.addons]
        else:
            addon_dirs = reader.discover(repo_root)
        findings = []
        for directory in addon_dirs:
            findings.extend(lint_addon(directory, repo_root))

    for finding in findings:
        if args.format == "github":
            print(finding.format_github())
        else:
            print(finding.format_text())

    errors = sum(1 for finding in findings if finding.level == "error")
    warnings = len(findings) - errors
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
