"""Tests for the Supervisor contract module."""

from __future__ import annotations

import pytest

from scripts import supervisor as ha


def test_map_types_split_current_and_legacy():
    """The 2026.07 rename: app_* names current, addon_* names legacy."""
    assert "app_config" in ha.MAP_TYPES
    assert "all_app_configs" in ha.MAP_TYPES
    assert "local_apps" in ha.MAP_TYPES
    assert "addon_config" in ha.MAP_TYPES_LEGACY
    assert "all_addon_configs" in ha.MAP_TYPES_LEGACY
    assert "addons" in ha.MAP_TYPES_LEGACY
    for legacy in ha.MAP_TYPES_LEGACY:
        assert not ha.is_current_map_type(legacy)
        assert ha.is_legacy_map_type(legacy)
        assert ha.is_known_map_type(legacy)


def test_container_paths_match_supervisor_constants():
    """Container paths from supervisor/docker/const.py."""
    assert ha.container_path("app_config") == "/config"
    assert ha.container_path("addon_config") == "/config"
    assert ha.container_path("all_app_configs") == "/app_configs"
    assert ha.container_path("all_addon_configs") == "/addon_configs"
    assert ha.container_path("local_apps") == "/local_apps"
    assert ha.container_path("addons") == "/addons"
    assert ha.container_path("homeassistant_config") == "/homeassistant"
    assert ha.container_path("share") == "/share"
    assert ha.container_path("media") == "/media"
    assert ha.container_path("ssl") == "/ssl"
    assert ha.container_path("backup") == "/backup"
    assert ha.container_path("unknown") is None


@pytest.mark.parametrize(
    ("entry", "expected"),
    [
        (
            "share",
            {"type": "share", "read_only": True, "path": None},
        ),
        (
            "app_config:rw",
            {"type": "app_config", "read_only": False, "path": None},
        ),
        (
            "ssl:ro",
            {"type": "ssl", "read_only": True, "path": None},
        ),
        (
            {"type": "media"},
            {"type": "media", "read_only": True, "path": None},
        ),
        (
            {"type": "share", "read_only": False, "path": "/custom/share"},
            {"type": "share", "read_only": False, "path": "/custom/share"},
        ),
    ],
)
def test_parse_volume_forms(entry, expected):
    """String and dict forms normalise to the Supervisor's {type, read_only, path}."""
    assert ha.parse_volume(entry) == expected


@pytest.mark.parametrize(
    "entry",
    ["share:rx", "", "Share", {"read_only": True}, {"type": ""}, 42, None],
)
def test_parse_volume_rejects_malformed_entries(entry):
    """Malformed entries return None like the Supervisor's migration does."""
    assert ha.parse_volume(entry) is None


def test_advisories_legacy_map_type():
    """Legacy map types get a Supervisor-style advisory."""
    messages = ha.advisories({"name": "x", "map": ["addon_config:rw"]})
    assert any("addon_config" in message for message in messages)


def test_advisories_invalid_map_entry():
    messages = ha.advisories({"name": "x", "map": ["not a map entry"]})
    assert any("invalid map entry" in message for message in messages)


def test_advisories_advanced_field():
    messages = ha.advisories({"name": "x", "advanced": True})
    assert any("advanced" in message for message in messages)


def test_advisories_full_access_with_devices():
    messages = ha.advisories(
        {"name": "x", "full_access": True, "devices": ["/dev/ttyAMA0"]}
    )
    assert any("full_access" in message for message in messages)


def test_advisories_cold_backup_with_commands():
    messages = ha.advisories({"name": "x", "backup": "cold", "backup_pre": "stop.sh"})
    assert any("cold backups" in message for message in messages)


def test_advisories_deprecated_arch():
    messages = ha.advisories({"name": "x", "arch": ["armv7", "amd64"]})
    assert any("armv7" in message for message in messages)


def test_advisories_clean_manifest():
    """A modern, clean manifest triggers no advisories."""
    config = {
        "name": "x",
        "arch": ["aarch64", "amd64"],
        "map": ["app_config:rw", "share:rw"],
        "devices": ["/dev/ttyAMA0"],
    }
    assert ha.advisories(config) == []
