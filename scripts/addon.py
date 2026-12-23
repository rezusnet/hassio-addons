#!/usr/bin/env python3
"""Manifest reader -- the single parser for an add-on's manifest.

Callers get a normalised, immutable view of one add-on (:class:`Addon`)
instead of parsing ``config.yaml`` themselves. What a manifest *means*
(defaults, mapping types, container paths, advisories) comes from
``scripts/supervisor.py``; this module only reads and normalises.

The reader is lenient about missing required fields (they surface as empty
values so repo lint can report them); an unreadable or non-mapping manifest
raises :class:`ManifestError`.

CLI::

    python3 scripts/addon.py <addon> [--arch ARCH] [--json | --github-output]
    python3 scripts/addon.py --changed BASE [--head HEAD] [--github-output]
    python3 scripts/addon.py --discover
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from dataclasses import fields as dataclass_fields
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

try:  # imported as a package (tests, other scripts)
    from scripts import supervisor as ha
except ModuleNotFoundError:  # executed directly: python3 scripts/addon.py
    import supervisor as ha  # type: ignore[no-redef]

# Add-on files whose change requires a rebuild (see CONTEXT.md: "Changed").
BUILD_AFFECTING_NAMES = frozenset(
    {
        "config.yaml",
        "config.yml",
        "config.json",
        "build.json",
        "build.yaml",
        "build.yml",
        "apparmor.txt",
    }
)


class ManifestError(RuntimeError):
    """An add-on directory has no readable manifest."""


@dataclass(frozen=True)
class Volume:
    """One normalised ``map`` entry (Supervisor ``FolderMapping`` equivalent)."""

    type: str
    read_only: bool = True
    path: str | None = None

    def as_dict(self) -> dict[str, Any]:
        """Plain-data view (JSON serialisable)."""
        return {"type": self.type, "read_only": self.read_only, "path": self.path}


@dataclass(frozen=True)
class Addon:
    """Normalised view of one add-on directory and its manifest."""

    path: Path
    config_file: Path
    build: dict[str, Any]
    slug: str
    name: str
    description: str
    version: str
    url: str | None
    arch: tuple[str, ...]
    homeassistant: str | None
    image: str | None
    init: bool
    ingress: bool
    ingress_port: int
    ingress_entry: str
    ingress_stream: bool
    panel_icon: str
    panel_title: str | None
    panel_admin: bool
    host_network: bool
    host_dbus: bool
    host_pid: bool
    host_ipc: bool
    host_uts: bool
    udev: bool
    tmpfs: bool
    apparmor: Any
    full_access: bool
    advanced: bool
    startup: str
    boot: str
    stage: str
    log_format: str
    backup: str
    timeout: int
    privileged: tuple[str, ...]
    devices: tuple[str, ...]
    audio: bool
    video: bool
    gpio: bool
    usb: bool
    uart: bool
    devicetree: bool
    kernel_modules: bool
    realtime: bool
    hassio_api: bool
    homeassistant_api: bool
    docker_api: bool
    auth_api: bool
    stdin: bool
    legacy: bool
    watchdog: str | None
    webui: str | None
    discovery: tuple[str, ...]
    services: tuple[str, ...]
    backup_exclude: tuple[str, ...]
    backup_pre: str | None
    backup_post: str | None
    ports: dict[str, Any]
    ports_description: dict[str, str]
    environment: dict[str, str]
    options: dict[str, Any]
    schema: dict[str, Any] | bool
    map: tuple[Volume, ...]
    warnings: tuple[str, ...]
    raw: dict[str, Any]

    def image_for(self, arch: str) -> str | None:
        """Image reference for ``arch``, mirroring Supervisor ``_image()``."""
        if not self.image:
            return None
        return self.image.format(arch=arch)

    def build_architectures(self) -> tuple[str, ...]:
        """Architectures to build: ``build.json`` keys, else the manifest arch."""
        build_from = self.build.get("build_from")
        if isinstance(build_from, dict) and build_from:
            return tuple(str(key) for key in build_from)
        return self.arch

    def build_from_for(self, arch: str) -> str | None:
        """Base image for ``arch`` from ``build.json`` (string or dict form)."""
        build_from = self.build.get("build_from")
        if isinstance(build_from, str):
            value = build_from.strip()
            return value or None
        if isinstance(build_from, dict):
            value = str(build_from.get(arch) or "").strip()
            return value or None
        return None

    def dockerfile_for(self, arch: str) -> Path | None:
        """Dockerfile for ``arch``: ``Dockerfile.<arch>`` else ``Dockerfile``."""
        per_arch = self.path / f"Dockerfile.{arch}"
        if per_arch.is_file():
            return per_arch
        default = self.path / "Dockerfile"
        return default if default.is_file() else None

    def as_dict(self) -> dict[str, Any]:
        """Plain-data view (JSON serialisable)."""
        data: dict[str, Any] = {}
        for field in dataclass_fields(self):
            value = getattr(self, field.name)
            if isinstance(value, Path):
                value = str(value)
            elif isinstance(value, tuple):
                value = [
                    item.as_dict() if isinstance(item, Volume) else item
                    for item in value
                ]
            elif isinstance(value, Volume):
                value = value.as_dict()
            data[field.name] = value
        return data


def _load_document(path: Path) -> Any:
    try:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".json":
            return json.loads(text)
        return yaml.safe_load(text)
    except (OSError, ValueError, yaml.YAMLError) as error:
        raise ManifestError(f"cannot read {path}: {error}") from error


def find_manifest(addon_dir: str | Path) -> Path | None:
    """Return the manifest file of ``addon_dir`` (Supervisor suffix order)."""
    directory = Path(addon_dir)
    for suffix in ha.CONFIG_SUFFIXES:
        candidate = directory / f"config{suffix}"
        if candidate.is_file():
            return candidate
    return None


def find_build_file(addon_dir: str | Path) -> Path | None:
    """Return the build configuration file of ``addon_dir``, if any."""
    directory = Path(addon_dir)
    for name in ha.BUILD_FILE_NAMES:
        candidate = directory / name
        if candidate.is_file():
            return candidate
    return None


def _string_tuple(value: Any) -> tuple[str, ...]:
    if not isinstance(value, (list, tuple)):
        return ()
    return tuple(str(item) for item in value)


def _string_or_none(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _build_addon(
    directory: Path,
    config_file: Path,
    raw: dict[str, Any],
    build: dict[str, Any],
) -> Addon:
    """Build an :class:`Addon` from an already parsed manifest and build file."""
    volumes: list[Volume] = []
    for entry in raw.get("map") or []:
        parsed = ha.parse_volume(entry)
        if parsed is None:
            continue
        volumes.append(
            Volume(
                type=parsed["type"],
                read_only=parsed["read_only"],
                path=parsed["path"],
            )
        )

    defaults = ha.APP_CONFIG_DEFAULTS
    options = raw.get("options")
    schema = raw.get("schema", defaults["schema"])
    ports = raw.get("ports")
    ports_description = raw.get("ports_description")
    environment = raw.get("environment")

    return Addon(
        path=directory,
        config_file=config_file,
        build=build,
        slug=str(raw.get("slug") or ""),
        name=str(raw.get("name") or ""),
        description=str(raw.get("description") or ""),
        version=str(raw.get("version") or ""),
        url=_string_or_none(raw.get("url")),
        arch=_string_tuple(raw.get("arch")),
        homeassistant=_string_or_none(raw.get("homeassistant")),
        image=_string_or_none(raw.get("image")),
        init=raw.get("init", defaults["init"]),
        ingress=raw.get("ingress", defaults["ingress"]),
        ingress_port=raw.get("ingress_port", defaults["ingress_port"]),
        ingress_entry=raw.get("ingress_entry", defaults["ingress_entry"]),
        ingress_stream=raw.get("ingress_stream", defaults["ingress_stream"]),
        panel_icon=raw.get("panel_icon", defaults["panel_icon"]),
        panel_title=_string_or_none(raw.get("panel_title")),
        panel_admin=raw.get("panel_admin", defaults["panel_admin"]),
        host_network=raw.get("host_network", defaults["host_network"]),
        host_dbus=raw.get("host_dbus", defaults["host_dbus"]),
        host_pid=raw.get("host_pid", defaults["host_pid"]),
        host_ipc=raw.get("host_ipc", defaults["host_ipc"]),
        host_uts=raw.get("host_uts", defaults["host_uts"]),
        udev=raw.get("udev", defaults["udev"]),
        tmpfs=raw.get("tmpfs", defaults["tmpfs"]),
        apparmor=raw.get("apparmor", defaults["apparmor"]),
        full_access=raw.get("full_access", defaults["full_access"]),
        advanced=raw.get("advanced", defaults["advanced"]),
        startup=raw.get("startup", defaults["startup"]),
        boot=raw.get("boot", defaults["boot"]),
        stage=raw.get("stage", defaults["stage"]),
        log_format=raw.get("log_format", defaults["log_format"]),
        backup=raw.get("backup", defaults["backup"]),
        timeout=raw.get("timeout", defaults["timeout"]),
        privileged=_string_tuple(raw.get("privileged")),
        devices=_string_tuple(raw.get("devices")),
        audio=raw.get("audio", defaults["audio"]),
        video=raw.get("video", defaults["video"]),
        gpio=raw.get("gpio", defaults["gpio"]),
        usb=raw.get("usb", defaults["usb"]),
        uart=raw.get("uart", defaults["uart"]),
        devicetree=raw.get("devicetree", defaults["devicetree"]),
        kernel_modules=raw.get("kernel_modules", defaults["kernel_modules"]),
        realtime=raw.get("realtime", defaults["realtime"]),
        hassio_api=raw.get("hassio_api", defaults["hassio_api"]),
        homeassistant_api=raw.get("homeassistant_api", defaults["homeassistant_api"]),
        docker_api=raw.get("docker_api", defaults["docker_api"]),
        auth_api=raw.get("auth_api", defaults["auth_api"]),
        stdin=raw.get("stdin", defaults["stdin"]),
        legacy=raw.get("legacy", defaults["legacy"]),
        watchdog=_string_or_none(raw.get("watchdog")),
        webui=_string_or_none(raw.get("webui")),
        discovery=_string_tuple(raw.get("discovery")),
        services=_string_tuple(raw.get("services")),
        backup_exclude=_string_tuple(raw.get("backup_exclude")),
        backup_pre=_string_or_none(raw.get("backup_pre")),
        backup_post=_string_or_none(raw.get("backup_post")),
        ports=ports if isinstance(ports, dict) else {},
        ports_description=(
            ports_description if isinstance(ports_description, dict) else {}
        ),
        environment=environment if isinstance(environment, dict) else {},
        options=options if isinstance(options, dict) else {},
        schema=schema if isinstance(schema, (dict, bool)) else {},
        map=tuple(volumes),
        warnings=tuple(ha.advisories(raw)),
        raw=raw,
    )


def load(addon: str | Path) -> Addon:
    """Read ``addon`` (a directory) and return its normalised manifest view."""
    directory = Path(addon)
    config_file = find_manifest(directory) if directory.is_dir() else None
    if config_file is None:
        raise ManifestError(
            f"no manifest (config.yaml/config.yml/config.json) in {directory}"
        )

    raw = _load_document(config_file)
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise ManifestError(f"manifest {config_file} is not a mapping")

    build_file = find_build_file(directory)
    build = _load_document(build_file) if build_file else {}
    if not isinstance(build, dict):
        build = {}
    return _build_addon(directory, config_file, raw, build)


def _git_show(root: Path, rev: str, rel_path: str) -> str | None:
    result = subprocess.run(
        ["git", "show", f"{rev}:{rel_path}"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout


def load_revision(root: str | Path, rev: str, addon: str | Path) -> Addon | None:
    """Load an add-on's manifest as it was at git revision ``rev``.

    Returns ``None`` when the add-on had no manifest at that revision.
    """
    root_path = Path(root).resolve()
    directory = Path(addon)
    for suffix in ha.CONFIG_SUFFIXES:
        rel_path = f"{directory}/config{suffix}"
        text = _git_show(root_path, rev, rel_path)
        if text is None:
            continue
        try:
            raw = json.loads(text) if suffix == ".json" else yaml.safe_load(text)
        except (ValueError, yaml.YAMLError) as error:
            raise ManifestError(f"cannot parse {rev}:{rel_path}: {error}") from error
        if not isinstance(raw, dict):
            raw = {}
        build: dict[str, Any] = {}
        for name in ha.BUILD_FILE_NAMES:
            build_text = _git_show(root_path, rev, f"{directory}/{name}")
            if build_text is None:
                continue
            try:
                parsed = (
                    json.loads(build_text)
                    if name.endswith(".json")
                    else yaml.safe_load(build_text)
                )
            except (ValueError, yaml.YAMLError):
                parsed = {}
            build = parsed if isinstance(parsed, dict) else {}
            break
        return _build_addon(directory, Path(rel_path), raw, build)
    return None


def discover(root: str | Path = ".") -> list[Path]:
    """List add-on directories under ``root`` the way the Supervisor finds them.

    Recursive ``config.*`` glob (hidden directories and ``rootfs`` subtrees
    skipped), suffix in :data:`scripts.supervisor.CONFIG_SUFFIXES`.
    """
    root_path = Path(root)
    addons: set[Path] = set()
    for config in root_path.glob("**/config.*"):
        if not config.is_file() or config.suffix not in ha.CONFIG_SUFFIXES:
            continue
        parts = config.relative_to(root_path).parts
        if any(part.startswith(".") or part == "rootfs" for part in parts):
            continue
        addons.add(config.parent)
    return sorted(addons)


def _is_build_affecting(rel_path: str) -> bool:
    parts = rel_path.split("/")
    if len(parts) < 2:
        return False
    inner = "/".join(parts[1:])
    if inner in BUILD_AFFECTING_NAMES:
        return True
    if inner.startswith("rootfs/"):
        return True
    return inner == "Dockerfile" or inner.startswith("Dockerfile.")


def changed_paths(
    root: str | Path = ".", base: str | None = None, head: str = "HEAD"
) -> list[str]:
    """All repository paths changed between ``base`` and ``head``.

    ``base`` empty or all zeroes means "everything at ``head``" (first push).
    """
    root_path = Path(root).resolve()
    if base in (None, "", "0" * 40):
        cmd = [
            "git",
            "diff-tree",
            "--root",
            "--no-commit-id",
            "--name-only",
            "-r",
            head,
        ]
    else:
        cmd = ["git", "diff", "--name-only", str(base), head]
    result = subprocess.run(
        cmd, cwd=root_path, capture_output=True, text=True, check=True
    )
    return [line for line in result.stdout.splitlines() if line.strip()]


def changed(
    root: str | Path = ".", base: str | None = None, head: str = "HEAD"
) -> list[str]:
    """Add-on directories whose build-affecting files changed."""
    root_path = Path(root).resolve()
    names = sorted(
        {
            path.split("/")[0]
            for path in changed_paths(root, base, head)
            if _is_build_affecting(path)
        }
    )
    return [name for name in names if find_manifest(root_path / name) is not None]


def _upstream_version(addon_dir: Path) -> str | None:
    """Return the normalised ``upstream_version`` from ``updater.json``."""
    updater = addon_dir / "updater.json"
    if not updater.is_file():
        return None
    try:
        data = json.loads(updater.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    value = str(data.get("upstream_version") or "").strip().lstrip("v")
    return value or None


def _collapse(value: Any) -> str:
    """Render a manifest value as a single line (build-args are line-based)."""
    return " ".join(str(value or "").split())


def _heredoc(key: str, value: str) -> list[str]:
    return [f"{key}<<__EOF__", value, "__EOF__"]


def _first_port(addon: Addon) -> str:
    for key in addon.ports:
        return str(key).split("/")[0]
    return ""


def github_outputs(
    addon: Addon,
    arch: str | None = None,
    *,
    repository: str = "",
    sha: str = "",
    build_date: str | None = None,
) -> list[str]:
    """Render the ``$GITHUB_OUTPUT`` block the build workflows consume.

    Arch-dependent values are computed for ``arch`` (the matrix architecture,
    defaulting to the add-on's first declared architecture). ``health_port`` is
    the CI probing convention (first declared port); the container harness owns
    the policy.
    """
    effective_arch = arch or (addon.arch[0] if addon.arch else "amd64")
    date = build_date or datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    image = addon.image_for(effective_arch) or ""
    version = _collapse(addon.version)
    name = _collapse(addon.name)
    description = _collapse(addon.description)
    url = _collapse(addon.url)
    architectures = addon.build_architectures()
    build_from = addon.build_from_for(effective_arch) or ""

    labels = [
        f"io.hass.name={name}",
        f"io.hass.description={description}",
        "io.hass.type=addon",
    ]
    if url:
        labels.append(f"io.hass.url={url}")

    build_args = [
        f"BUILD_ARCH={effective_arch}",
        f"BUILD_VERSION={version}",
        f"BUILD_DATE={date}",
        f"BUILD_DESCRIPTION={description}",
        f"BUILD_NAME={name}",
        f"BUILD_REF={sha}",
        f"BUILD_REPOSITORY={repository}",
    ]
    if build_from:
        build_args.insert(2, f"BUILD_FROM={build_from}")
    upstream = _upstream_version(addon.path)
    if upstream:
        build_args.append(f"BUILD_UPSTREAM_VERSION={upstream}")

    dockerfile = addon.dockerfile_for(effective_arch)
    dockerfile_path = str(dockerfile or (addon.path / "Dockerfile"))

    lines: list[str] = []
    lines.append(f"image={image}")
    lines.append(f"image_tag={image}:{version}" if image else "image_tag=")
    lines.append(f"version={version}")
    lines.append(f"upstream_version={upstream or ''}")
    lines.append(f"name={name}")
    lines.append(f"description={description}")
    lines.append(f"url={url}")
    lines.append(f"architectures={json.dumps(list(architectures))}")
    lines.append(f"build_arch={'true' if effective_arch in architectures else 'false'}")
    lines.append(f"has_dockerfile={'true' if dockerfile else 'false'}")
    lines.append(f"dockerfile={dockerfile_path}")
    lines.append(f"build_from={build_from}")
    lines.append(f"build_date={date}")
    lines.extend(_heredoc("labels", "\n".join(labels)))
    lines.extend(_heredoc("build_args", "\n".join(build_args)))
    for pair_arch in ("amd64", "aarch64"):
        present = pair_arch in architectures
        pair_from = addon.build_from_for(pair_arch) or ""
        lines.append(f"{pair_arch}={'true' if present else 'false'}")
        lines.append(f"{pair_arch}_build_from={pair_from}")
    lines.append(f"health_port={_first_port(addon)}")
    lines.append(f"has_ingress={'true' if addon.ingress else 'false'}")
    lines.append(f"ingress_port={addon.ingress_port}")
    lines.append(f"host_network={'true' if addon.host_network else 'false'}")
    lines.append(f"host_dbus={'true' if addon.host_dbus else 'false'}")
    lines.append(f"udev={'true' if addon.udev else 'false'}")
    lines.append(f"options_json={json.dumps(addon.options)}")
    lines.append(f"maps_json={json.dumps(addon.raw.get('map') or [])}")
    lines.append(f"devices_json={json.dumps(list(addon.devices))}")
    lines.append(f"privileged_json={json.dumps(list(addon.privileged))}")
    lines.append(f"env_vars_json={json.dumps(addon.environment)}")
    return lines


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Manifest reader for hassio-addons")
    parser.add_argument("addon", nargs="?", help="add-on directory")
    parser.add_argument("--repo", default=".", help="repository root")
    parser.add_argument("--arch", help="architecture for arch-dependent outputs")
    parser.add_argument(
        "--discover", action="store_true", help="list add-on directories"
    )
    parser.add_argument("--changed", metavar="BASE", help="add-ons changed since BASE")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument(
        "--json", dest="as_json", action="store_true", help="print JSON (default)"
    )
    parser.add_argument(
        "--github-output",
        action="store_true",
        help="print GITHUB_OUTPUT lines",
    )
    parser.add_argument("--build-date", help="BUILD_DATE value (default: now, UTC)")
    parser.add_argument("--repository", default=os.environ.get("GITHUB_REPOSITORY", ""))
    parser.add_argument("--sha", default=os.environ.get("GITHUB_SHA", ""))
    args = parser.parse_args(argv)

    if args.discover:
        directories = [str(path) for path in discover(args.repo)]
        if args.github_output:
            print(f"addons={json.dumps(directories)}")
        else:
            print(json.dumps(directories))
        return 0

    if args.changed is not None:
        names = changed(args.repo, args.changed, args.head)
        if args.github_output:
            print(f"changed_addons={json.dumps(names)}")
        else:
            print(json.dumps(names))
        return 0

    addon_path = args.addon or "."
    try:
        addon = load(addon_path)
    except ManifestError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if args.github_output:
        lines = github_outputs(
            addon,
            args.arch,
            repository=args.repository,
            sha=args.sha,
            build_date=args.build_date,
        )
        print("\n".join(lines))
        return 0

    print(json.dumps(addon.as_dict(), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
