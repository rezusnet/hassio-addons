"""Home Assistant Supervisor contract for add-on manifests.

Single source of truth for what the Home Assistant Supervisor defines about an
add-on manifest: accepted values, defaults, deprecated names and the
in-container paths that mapping types resolve to. The manifest reader
(``scripts/addon.py``), repo lint, the container harness and the updater read
these facts from here instead of re-implementing them.

Mirrors Home Assistant Supervisor 2026.07+:

* ``supervisor/apps/validate.py`` -- ``_SCHEMA_APP_CONFIG``,
  ``_migrate_app_config``, ``_warn_app_config``
* ``supervisor/apps/const.py`` -- ``MappingType``, ``RE_SLUG``
* ``supervisor/docker/const.py`` -- ``PATH_*`` container paths
* ``supervisor/apps/model.py`` -- ``_image``

When the Supervisor changes these rules, update this file only.
"""

from __future__ import annotations

import re
from typing import Any

# File suffixes the Supervisor reads for a manifest (FILE_SUFFIX_CONFIGURATION),
# in its lookup order.
CONFIG_SUFFIXES = (".yaml", ".yml", ".json")

# Build configuration file names, in the builder's lookup order.
BUILD_FILE_NAMES = ("build.json", "build.yaml", "build.yml")

# Architectures (supervisor/const.py ARCH_ALL / ARCH_DEPRECATED).
ARCH_SUPPORTED = ("aarch64", "amd64")
ARCH_DEPRECATED = ("armhf", "armv7", "i386")

# Required manifest fields (_SCHEMA_APP_CONFIG: vol.Required(...)).
REQUIRED_FIELDS = ("name", "version", "slug", "description", "arch")

# Supervisor patterns: app slug (RE_SLUG) and container port keys (docker_port).
SLUG_PATTERN = re.compile(r"^[-_.A-Za-z0-9]+$")
PORT_PATTERN = re.compile(r"^\d+(?:/tcp|/udp)?$")

# MappingType: current names and the legacy names deprecated in Supervisor 2026.07.
MAP_TYPES = (
    "data",
    "config",
    "ssl",
    "local_apps",
    "backup",
    "share",
    "media",
    "homeassistant_config",
    "all_app_configs",
    "app_config",
)
MAP_TYPES_LEGACY = ("addons", "all_addon_configs", "addon_config")

# Legacy name -> current name (Supervisor 2026.07 rename).
MAP_TYPE_REPLACEMENTS = {
    "addons": "local_apps",
    "all_addon_configs": "all_app_configs",
    "addon_config": "app_config",
}

# Mapping types that require Supervisor 2026.07+ (the app_* generation).
APP_MAP_TYPES = ("app_config", "all_app_configs", "local_apps")

# Container path each mapping type is mounted at (docker/app.py + docker/const.py).
MAP_CONTAINER_PATHS = {
    "data": "/data",
    "config": "/config",
    "ssl": "/ssl",
    "local_apps": "/local_apps",
    "addons": "/addons",
    "backup": "/backup",
    "share": "/share",
    "media": "/media",
    "homeassistant_config": "/homeassistant",
    "all_app_configs": "/app_configs",
    "all_addon_configs": "/addon_configs",
    "app_config": "/config",
    "addon_config": "/config",
}

# Minimum Home Assistant Core version whose Supervisor understands the app_*
# mapping names (Supervisor 2026.07 shipped with Core 2026.7.0).
APP_MAP_HOMEASSISTANT_FLOOR = "2026.7.0"

# Manifest defaults from _SCHEMA_APP_CONFIG (key -> Supervisor default).
APP_CONFIG_DEFAULTS: dict[str, Any] = {
    "init": True,
    "ingress": False,
    "ingress_port": 8099,
    "ingress_entry": "/",
    "ingress_stream": False,
    "panel_icon": "mdi:puzzle",
    "panel_admin": True,
    "host_network": False,
    "host_dbus": False,
    "host_pid": False,
    "host_ipc": False,
    "host_uts": False,
    "udev": False,
    "tmpfs": False,
    "apparmor": True,
    "full_access": False,
    "advanced": False,
    "startup": "application",
    "boot": "auto",
    "stage": "stable",
    "log_format": "plain",
    "backup": "hot",
    "timeout": 10,
    "audio": False,
    "video": False,
    "gpio": False,
    "usb": False,
    "uart": False,
    "devicetree": False,
    "kernel_modules": False,
    "realtime": False,
    "hassio_api": False,
    "homeassistant_api": False,
    "docker_api": False,
    "auth_api": False,
    "stdin": False,
    "legacy": False,
    "options": {},
    "schema": {},
}

# Translation file schema (SCHEMA_APP_TRANSLATIONS): allowed top-level keys.
TRANSLATION_TOP_LEVEL = ("configuration", "network")
TRANSLATION_ENTRY_KEYS = ("name", "description", "fields")

_VOLUME_STRING_PATTERN = re.compile(r"^(?P<type>[a-z_]+)(?::(?P<mode>rw|ro))?$")


def is_current_map_type(mapping_type: str) -> bool:
    """Return True for a mapping type the Supervisor accepts today."""
    return mapping_type in MAP_TYPES


def is_legacy_map_type(mapping_type: str) -> bool:
    """Return True for a mapping type deprecated in Supervisor 2026.07."""
    return mapping_type in MAP_TYPES_LEGACY


def is_known_map_type(mapping_type: str) -> bool:
    """Return True for any mapping type the Supervisor parses (current or legacy)."""
    return mapping_type in MAP_TYPES or mapping_type in MAP_TYPES_LEGACY


def container_path(mapping_type: str) -> str | None:
    """Return the container path a mapping type is mounted at, or None."""
    return MAP_CONTAINER_PATHS.get(mapping_type)


def parse_volume(entry: Any) -> dict[str, Any] | None:
    """Normalise one ``map`` entry the way ``_migrate_app_config`` does.

    Accepts the string form (``type``, ``type:rw``, ``type:ro``) and the dict
    form (``{"type": ..., "read_only": bool, "path": str}``). Returns ``None``
    for malformed entries -- the Supervisor logs and skips them the same way.
    Unknown mapping types still normalise (callers decide validity).
    """
    if isinstance(entry, str):
        match = _VOLUME_STRING_PATTERN.match(entry.strip())
        if match is None:
            return None
        return {
            "type": match.group("type"),
            "read_only": match.group("mode") != "rw",
            "path": None,
        }
    if isinstance(entry, dict):
        mapping_type = entry.get("type")
        if not isinstance(mapping_type, str) or not mapping_type.strip():
            return None
        read_only = entry.get("read_only", True)
        if not isinstance(read_only, bool):
            read_only = True
        path = entry.get("path")
        if not isinstance(path, str) or not path:
            path = None
        return {"type": mapping_type.strip(), "read_only": read_only, "path": path}
    return None


def advisories(config: dict[str, Any]) -> list[str]:
    """Return the Supervisor-style advisories a manifest would trigger.

    Mirrors ``_migrate_app_config`` warnings and ``_warn_app_config``.
    """
    messages: list[str] = []

    seen_legacy: set[str] = set()
    for entry in config.get("map") or []:
        volume = parse_volume(entry)
        if volume is None:
            messages.append(f"invalid map entry skipped: {entry!r}")
            continue
        mapping_type = volume["type"]
        if is_legacy_map_type(mapping_type) and mapping_type not in seen_legacy:
            seen_legacy.add(mapping_type)
            messages.append(
                f"legacy map type '{mapping_type}' is deprecated as of "
                "Supervisor 2026.07"
            )

    if "advanced" in config:
        messages.append(
            "'advanced' is deprecated since Supervisor 2026.03 and is ignored"
        )
    if config.get("full_access") and (
        config.get("devices")
        or config.get("uart")
        or config.get("usb")
        or config.get("gpio")
    ):
        messages.append(
            "full_access makes devices/uart/usb/gpio redundant and they are ignored"
        )
    if str(config.get("backup", "hot")) == "cold" and (
        config.get("backup_pre") or config.get("backup_post")
    ):
        messages.append("cold backups ignore backup_pre/backup_post")
    for arch in config.get("arch") or []:
        if arch in ARCH_DEPRECATED:
            messages.append(f"deprecated architecture '{arch}'")

    return messages
