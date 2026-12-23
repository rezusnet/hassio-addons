"""Tests for the manifest reader."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from scripts import addon

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_SCRIPT = REPO_ROOT / "scripts" / "addon.py"


def parse_github_output(text: str) -> dict[str, str]:
    """Parse GITHUB_OUTPUT lines (single-line keys and <<__EOF__ heredocs)."""
    result: dict[str, str] = {}
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if "<<__EOF__" in line:
            key = line.split("<<", 1)[0]
            index += 1
            chunk: list[str] = []
            while index < len(lines) and lines[index] != "__EOF__":
                chunk.append(lines[index])
                index += 1
            result[key] = "\n".join(chunk)
        elif "=" in line:
            key, value = line.split("=", 1)
            result[key] = value
        index += 1
    return result


def test_defaults_applied(addon_factory):
    """Supervisor schema defaults fill the normalised view."""
    addon_dir = addon_factory(
        manifest={"map": [], "ports": {}, "options": {}, "schema": {}}
    )
    loaded = addon.load(addon_dir)
    assert loaded.init is True
    assert loaded.ingress is False
    assert loaded.ingress_port == 8099
    assert loaded.ingress_entry == "/"
    assert loaded.ingress_stream is False
    assert loaded.panel_icon == "mdi:puzzle"
    assert loaded.panel_admin is True
    assert loaded.apparmor is True
    assert loaded.host_network is False
    assert loaded.host_dbus is False
    assert loaded.udev is False
    assert loaded.full_access is False
    assert loaded.advanced is False
    assert loaded.startup == "application"
    assert loaded.boot == "auto"
    assert loaded.stage == "stable"
    assert loaded.backup == "hot"
    assert loaded.timeout == 10


def test_map_normalisation(addon_factory):
    """String and dict map entries become Volume objects in order."""
    addon_dir = addon_factory(
        manifest={
            "map": [
                "app_config:rw",
                "ssl",
                {"type": "share", "read_only": False, "path": "/custom/share"},
            ]
        }
    )
    loaded = addon.load(addon_dir)
    assert [volume.as_dict() for volume in loaded.map] == [
        {"type": "app_config", "read_only": False, "path": None},
        {"type": "ssl", "read_only": True, "path": None},
        {"type": "share", "read_only": False, "path": "/custom/share"},
    ]


def test_invalid_map_entry_is_skipped_and_reported(addon_factory):
    addon_dir = addon_factory(manifest={"map": ["share:rw", "not valid!"]})
    loaded = addon.load(addon_dir)
    assert [volume.type for volume in loaded.map] == ["share"]
    assert any("invalid map entry" in warning for warning in loaded.warnings)


def test_legacy_map_type_warning(addon_factory):
    addon_dir = addon_factory(manifest={"map": ["addon_config:rw"]})
    loaded = addon.load(addon_dir)
    assert any("addon_config" in warning for warning in loaded.warnings)


def test_image_for_arch(addon_factory):
    addon_dir = addon_factory(manifest={"image": "ghcr.io/rezusnet/demo-{arch}"})
    loaded = addon.load(addon_dir)
    assert loaded.image_for("amd64") == "ghcr.io/rezusnet/demo-amd64"
    assert loaded.image_for("aarch64") == "ghcr.io/rezusnet/demo-aarch64"


def test_image_for_missing_image(addon_factory):
    """No image means a local build (Supervisor need_build)."""
    addon_dir = addon_factory(manifest={"image": None})
    loaded = addon.load(addon_dir)
    assert loaded.image is None
    assert loaded.image_for("amd64") is None


def test_build_from_dict_and_string(addon_factory):
    addon_dir = addon_factory(
        build={
            "build_from": {
                "amd64": "ghcr.io/example/base:1",
                "aarch64": "ghcr.io/example/base:2",
            }
        }
    )
    loaded = addon.load(addon_dir)
    assert loaded.build_from_for("amd64") == "ghcr.io/example/base:1"
    assert loaded.build_from_for("aarch64") == "ghcr.io/example/base:2"
    assert loaded.build_architectures() == ("amd64", "aarch64")

    addon_dir = addon_factory(name="string-build", build={"build_from": "debian:12"})
    loaded = addon.load(addon_dir)
    assert loaded.build_from_for("amd64") == "debian:12"
    assert loaded.build_architectures() == ("aarch64", "amd64")


def test_build_architectures_without_build_file(addon_factory):
    addon_dir = addon_factory(manifest={"arch": ["amd64"]})
    loaded = addon.load(addon_dir)
    assert loaded.build_architectures() == ("amd64",)
    assert loaded.build_from_for("amd64") is None


def test_dockerfile_for_arch(addon_factory):
    addon_dir = addon_factory(files={"Dockerfile": "FROM scratch\n"})
    loaded = addon.load(addon_dir)
    assert loaded.dockerfile_for("amd64") == addon_dir / "Dockerfile"

    (addon_dir / "Dockerfile.aarch64").write_text("FROM scratch\n", encoding="utf-8")
    assert loaded.dockerfile_for("aarch64") == addon_dir / "Dockerfile.aarch64"
    assert loaded.dockerfile_for("amd64") == addon_dir / "Dockerfile"

    empty_dir = addon_factory(name="no-dockerfile")
    assert addon.load(empty_dir).dockerfile_for("amd64") is None


def test_manifest_suffix_forms(addon_factory):
    assert (
        addon.load(addon_factory(name="yml", config_name="config.yml")).slug == "demo"
    )
    assert (
        addon.load(addon_factory(name="json", config_name="config.json")).slug == "demo"
    )


def test_manifest_suffix_precedence(tmp_path):
    """config.yaml wins over config.yml over config.json (Supervisor order)."""
    addon_dir = tmp_path / "demo"
    addon_dir.mkdir()
    (addon_dir / "config.yaml").write_text(
        yaml.safe_dump({"slug": "from-yaml", "name": "A", "version": "1"}),
        encoding="utf-8",
    )
    (addon_dir / "config.json").write_text(
        json.dumps({"slug": "from-json", "name": "A", "version": "1"}),
        encoding="utf-8",
    )
    assert addon.load(addon_dir).slug == "from-yaml"


def test_missing_manifest_raises(tmp_path):
    with pytest.raises(addon.ManifestError):
        addon.load(tmp_path)


def test_unparseable_manifest_raises(addon_factory):
    addon_dir = addon_factory()
    (addon_dir / "config.yaml").write_text("name: [unclosed", encoding="utf-8")
    with pytest.raises(addon.ManifestError):
        addon.load(addon_dir)


def test_lenient_about_missing_required_fields(tmp_path):
    """Lint reports missing fields; the reader must not crash on them."""
    addon_dir = tmp_path / "partial"
    addon_dir.mkdir()
    (addon_dir / "config.yaml").write_text(
        yaml.safe_dump({"slug": "partial"}), encoding="utf-8"
    )
    loaded = addon.load(addon_dir)
    assert loaded.slug == "partial"
    assert loaded.name == ""
    assert loaded.version == ""
    assert loaded.arch == ()


def test_discover_skips_hidden_rootfs_and_other_suffixes(addon_factory, tmp_path):
    addon_factory(name="real-one")
    hidden = tmp_path / ".hidden"
    hidden.mkdir()
    (hidden / "config.yaml").write_text("slug: hidden\n", encoding="utf-8")
    addon_factory(name="with-rootfs", files={"rootfs/config.yaml": "slug: nested\n"})
    (tmp_path / "templates").mkdir()
    (tmp_path / "templates" / "config.template").write_text("x", encoding="utf-8")

    discovered = [path.name for path in addon.discover(tmp_path)]
    assert discovered == ["real-one", "with-rootfs"]


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True
    )
    return result.stdout.strip()


def test_changed_counts_build_affecting_files_only(addon_factory, git_repo, tmp_path):
    repo = git_repo()
    for name in ("docs-only", "rootfs-change", "config-change"):
        addon_dir = repo / name
        addon_dir.mkdir()
        (addon_dir / "config.yaml").write_text(
            yaml.safe_dump(
                {
                    "name": name,
                    "version": "1.0.0",
                    "slug": name,
                    "description": "x",
                    "arch": ["amd64"],
                },
                sort_keys=False,
            ),
            encoding="utf-8",
        )
        (addon_dir / "DOCS.md").write_text("# docs\n", encoding="utf-8")
        (addon_dir / "Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "initial")
    base = _git(repo, "rev-parse", "HEAD")

    # Empty base means "first push": the whole initial commit counts.
    assert addon.changed(repo, None) == [
        "config-change",
        "docs-only",
        "rootfs-change",
    ]

    (repo / "docs-only" / "DOCS.md").write_text("# changed\n", encoding="utf-8")
    (repo / "rootfs-change" / "rootfs").mkdir()
    (repo / "rootfs-change" / "rootfs" / "99-run.sh").write_text(
        "#!/bin/sh\n", encoding="utf-8"
    )
    cfg = yaml.safe_load((repo / "config-change" / "config.yaml").read_text())
    cfg["version"] = "1.0.1"
    (repo / "config-change" / "config.yaml").write_text(
        yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8"
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "changes")

    assert addon.changed(repo, base) == ["config-change", "rootfs-change"]
    assert addon.changed(repo, None) == ["config-change", "rootfs-change"]


def test_github_outputs(addon_factory):
    addon_dir = addon_factory(
        manifest={
            "image": "ghcr.io/rezusnet/demo-{arch}",
            "ports": {"8080/tcp": 8080, "9090/tcp": 9090},
            "ingress": True,
            "ingress_port": 8080,
            "environment": {"PUID": "0"},
        },
        build={"build_from": {"amd64": "img:1", "aarch64": "img:2"}},
        files={
            "Dockerfile": "FROM scratch\n",
            "updater.json": json.dumps({"upstream_version": "v2.6.7"}),
        },
    )
    loaded = addon.load(addon_dir)
    lines = addon.github_outputs(
        loaded,
        "amd64",
        repository="rezusnet/hassio-addons",
        sha="abc123",
        build_date="2026-12-22T00:00:00+00:00",
    )
    outputs = parse_github_output("\n".join(lines))

    assert outputs["image"] == "ghcr.io/rezusnet/demo-amd64"
    assert outputs["image_tag"] == "ghcr.io/rezusnet/demo-amd64:1.0.0"
    assert outputs["version"] == "1.0.0"
    assert outputs["build_from"] == "img:1"
    assert json.loads(outputs["architectures"]) == ["amd64", "aarch64"]
    assert outputs["build_arch"] == "true"
    assert outputs["has_dockerfile"] == "true"
    assert outputs["dockerfile"] == str(addon_dir / "Dockerfile")
    assert outputs["health_port"] == "8080"
    assert outputs["has_ingress"] == "true"
    assert outputs["ingress_port"] == "8080"
    assert outputs["amd64"] == "true"
    assert outputs["amd64_build_from"] == "img:1"
    assert outputs["aarch64_build_from"] == "img:2"
    assert json.loads(outputs["options_json"]) == {"foo": "bar"}
    assert json.loads(outputs["maps_json"]) == ["app_config:rw", "media:rw"]
    assert json.loads(outputs["env_vars_json"]) == {"PUID": "0"}

    labels = outputs["labels"].splitlines()
    assert "io.hass.name=Demo" in labels
    assert "io.hass.type=addon" in labels
    build_args = outputs["build_args"].splitlines()
    assert "BUILD_ARCH=amd64" in build_args
    assert "BUILD_VERSION=1.0.0" in build_args
    assert "BUILD_FROM=img:1" in build_args
    assert "BUILD_REF=abc123" in build_args
    assert "BUILD_REPOSITORY=rezusnet/hassio-addons" in build_args
    assert "BUILD_DATE=2026-12-22T00:00:00+00:00" in build_args
    assert "BUILD_UPSTREAM_VERSION=2.6.7" in build_args
    assert outputs["upstream_version"] == "2.6.7"


def test_cli_json(addon_factory):
    addon_dir = addon_factory()
    result = subprocess.run(
        [sys.executable, str(ADDON_SCRIPT), str(addon_dir), "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    assert data["slug"] == "demo"
    assert data["map"][0]["type"] == "app_config"


def test_cli_github_output(addon_factory):
    addon_dir = addon_factory(files={"Dockerfile": "FROM scratch\n"})
    env = dict(os.environ, GITHUB_SHA="deadbeef", GITHUB_REPOSITORY="rezusnet/x")
    result = subprocess.run(
        [
            sys.executable,
            str(ADDON_SCRIPT),
            str(addon_dir),
            "--github-output",
            "--arch",
            "amd64",
            "--build-date",
            "2026-12-22T00:00:00+00:00",
        ],
        capture_output=True,
        text=True,
        check=True,
        env=env,
    )
    outputs = parse_github_output(result.stdout)
    assert outputs["image"] == "ghcr.io/rezusnet/demo-amd64"
    assert "BUILD_REF=deadbeef" in outputs["build_args"].splitlines()


def test_cli_changed(addon_factory, git_repo):
    repo = git_repo()
    for name in ("one", "two"):
        addon_dir = repo / name
        addon_dir.mkdir()
        (addon_dir / "config.yaml").write_text(
            yaml.safe_dump(
                {
                    "name": name,
                    "version": "1.0.0",
                    "slug": name,
                    "description": "x",
                    "arch": ["amd64"],
                }
            ),
            encoding="utf-8",
        )
        (addon_dir / "DOCS.md").write_text("# docs\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "initial")
    base = _git(repo, "rev-parse", "HEAD")
    (repo / "two" / "DOCS.md").write_text("# changed\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "docs")

    result = subprocess.run(
        [
            sys.executable,
            str(ADDON_SCRIPT),
            "--repo",
            str(repo),
            "--changed",
            base,
            "--github-output",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == "changed_addons=[]"
