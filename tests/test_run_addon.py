"""Tests for the container harness (pure argument-building helpers)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from scripts import addon as reader

REPO_ROOT = Path(__file__).resolve().parent.parent
HARNESS_PATH = REPO_ROOT / ".github" / "scripts" / "run_addon.py"


def _load_harness():
    spec = importlib.util.spec_from_file_location("run_addon", HARNESS_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


harness = _load_harness()


def test_health_target_prefers_image_env(addon_factory, monkeypatch):
    addon_dir = addon_factory(manifest={"ports": {"8080/tcp": 8080}})
    addon = reader.load(addon_dir)

    monkeypatch.setattr(
        harness,
        "_docker_env",
        lambda image: {"HEALTH_PORT": "8096", "HEALTH_URL": "health"},
    )
    assert harness.health_target(addon, "img") == ("8096", "/health", True)

    monkeypatch.setattr(harness, "_docker_env", lambda image: {})
    assert harness.health_target(addon, "img") == ("8080", "/", False)


def test_run_arguments_bridge_mode(addon_factory):
    addon_dir = addon_factory(
        manifest={
            "map": ["app_config:rw", "share"],
            "privileged": ["SYS_ADMIN"],
            "environment": {"PUID": "0"},
            "host_network": False,
            "udev": False,
            "host_dbus": False,
        }
    )
    addon = reader.load(addon_dir)
    args = harness.run_arguments(addon, "test-container", "8080")

    assert args[:2] == ["--name", "test-container"]
    assert "--network" not in args
    publish_at = args.index("--publish")
    assert args[publish_at + 1] == "127.0.0.1::8080"
    cap_at = args.index("--cap-add")
    assert args[cap_at + 1] == "SYS_ADMIN"
    volumes = [args[i + 1] for i, a in enumerate(args) if a == "-v"]
    assert "/data" in volumes
    assert "/config" in volumes
    assert "/share" in volumes
    assert all(
        ":" not in volume for volume in volumes if not volume.startswith("/run/")
    )
    env_at = args.index("-e")
    assert args[env_at + 1] == "PUID=0"


def test_run_arguments_host_network(addon_factory):
    addon_dir = addon_factory(manifest={"host_network": True, "map": []})
    addon = reader.load(addon_dir)
    args = harness.run_arguments(addon, "test", "8080")
    assert "--network" in args
    assert args[args.index("--network") + 1] == "host"
    assert "--publish" not in args


def test_mount_targets_use_supervisor_paths(addon_factory):
    addon_dir = addon_factory(manifest={"map": ["app_config:rw", "share", "media:rw"]})
    addon = reader.load(addon_dir)
    assert harness._mount_targets(addon) == ["/data", "/config", "/share", "/media"]


def test_exemption_slugs_exist():
    known = {path.name for path in reader.discover(REPO_ROOT)}
    assert harness.REQUIRES_CONFIGURATION <= known
    assert harness.HEALTH_UNVERIFIED <= known
    assert not (harness.REQUIRES_CONFIGURATION & harness.HEALTH_UNVERIFIED)
