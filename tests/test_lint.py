"""Tests for the repo lint module."""

from __future__ import annotations

import json
import struct
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

from scripts import lint

REPO_ROOT = Path(__file__).resolve().parent.parent
LINT_SCRIPT = REPO_ROOT / "scripts" / "lint.py"


def png_bytes(width: int, height: int) -> bytes:
    """Minimal PNG header carrying the given IHDR dimensions."""
    return (
        b"\x89PNG\r\n\x1a\n"
        + b"\x00\x00\x00\x0dIHDR"
        + struct.pack(">II", width, height)
        + b"\x00" * 16
    )


def write_valid_addon(
    root: Path,
    name: str = "demo",
    *,
    manifest: dict[str, Any] | None = None,
    files: dict[str, str] | None = None,
) -> Path:
    """Write an add-on that passes every lint rule."""
    data: dict[str, Any] = {
        "name": name.title(),
        "slug": name,
        "version": "1.0.0",
        "description": "Demo add-on",
        "arch": ["aarch64", "amd64"],
        "homeassistant": "2026.7.0",
        "image": f"ghcr.io/rezusnet/{name}-{{arch}}",
        "map": ["app_config:rw"],
        "ports": {"8080/tcp": 8080},
        "options": {"foo": "bar"},
        "schema": {"foo": "str"},
    }
    if manifest:
        data.update(manifest)

    addon_dir = root / name
    addon_dir.mkdir(parents=True, exist_ok=True)
    (addon_dir / "config.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
    )
    (addon_dir / "build.json").write_text(
        json.dumps({"build_from": {"aarch64": "base:1", "amd64": "base:1"}}),
        encoding="utf-8",
    )
    (addon_dir / "updater.json").write_text(
        json.dumps(
            {
                "slug": name,
                "source": "github",
                "tag_strategy": "direct",
                "upstream_repo": "example/demo",
            }
        ),
        encoding="utf-8",
    )
    (addon_dir / "Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
    (addon_dir / "CHANGELOG.md").write_text(
        "<!-- markdownlint-disable -->\n\n## 1.0.0 (2026-01-01)\n\nInitial.\n",
        encoding="utf-8",
    )
    (addon_dir / "DOCS.md").write_text(
        "# Demo\n\n| `foo` | the foo option |\n", encoding="utf-8"
    )
    translations = addon_dir / "translations"
    translations.mkdir(exist_ok=True)
    (translations / "en.yaml").write_text(
        yaml.safe_dump(
            {
                "configuration": {
                    "foo": {"name": "Foo", "description": "The foo option."}
                },
                "network": {"8080/tcp": "Web interface."},
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    (addon_dir / "icon.png").write_bytes(png_bytes(128, 128))

    for rel_path, content in (files or {}).items():
        target = addon_dir / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return addon_dir


def error_rules(findings: list[lint.Finding]) -> set[str]:
    return {finding.rule for finding in findings if finding.level == "error"}


def warning_rules(findings: list[lint.Finding]) -> set[str]:
    return {finding.rule for finding in findings if finding.level == "warning"}


def test_valid_addon_is_clean(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    assert lint.lint_addon(addon_dir, REPO_ROOT) == []


def test_required_fields(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"version": ""})
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    assert "manifest" in error_rules(findings)
    assert any("version" in finding.message for finding in findings)


def test_slug_must_match_directory(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"slug": "other"})
    assert "slug" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_unsupported_arch(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"arch": ["armv7", "amd64"]})
    assert "arch" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_image_requires_arch_placeholder(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"image": "ghcr.io/rezusnet/demo"})
    assert "image" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_option_without_schema(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        manifest={
            "options": {"foo": "bar", "extra": "x"},
            "schema": {"foo": "str"},
        },
    )
    assert "schema" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_schema_key_needs_default(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        manifest={"options": {"foo": "bar"}, "schema": {"foo": "str", "bar": "str"}},
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    assert "schema" in error_rules(findings)
    assert any("bar" in finding.message for finding in findings)


def test_optional_schema_key_needs_no_default(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        manifest={
            "options": {"foo": "bar"},
            "schema": {"foo": "str", "opt": "int?"},
        },
        files={
            "translations/en.yaml": yaml.safe_dump(
                {
                    "configuration": {
                        "foo": {"name": "Foo"},
                        "opt": {"name": "Opt"},
                    },
                    "network": {"8080/tcp": "Web interface."},
                },
                sort_keys=False,
            )
        },
    )
    assert "schema" not in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_port_keys_and_description(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        manifest={
            "ports": {"http": 8080},
            "ports_description": {"9999/tcp": "nope"},
        },
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [f.message for f in findings if f.rule == "ports" and f.level == "error"]
    assert any("http" in message for message in messages)
    assert any("9999/tcp" in message for message in messages)


def test_unknown_and_invalid_map_entries(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path, manifest={"map": ["bogus:rw", "not valid!"]}
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [f.message for f in findings if f.rule == "map" and f.level == "error"]
    assert any("unknown map type" in message for message in messages)
    assert any("invalid map entry" in message for message in messages)


def test_legacy_map_type_is_error(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"map": ["addon_config:rw"]})
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [f.message for f in findings if f.rule == "map" and f.level == "error"]
    assert any("app_config" in message for message in messages)
    # the Supervisor advisory is replaced by the structured error
    assert "advisory" not in warning_rules(findings)


def test_app_map_types_require_homeassistant_floor(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path, manifest={"homeassistant": "2025.5.0", "map": ["app_config:rw"]}
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [
        f.message for f in findings if f.rule == "homeassistant" and f.level == "error"
    ]
    assert any("2026.7.0" in message for message in messages)

    addon_dir = write_valid_addon(tmp_path / "ok", name="demo2")
    assert "homeassistant" not in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_no_map_needs_no_floor(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path, manifest={"homeassistant": "2024.1.0", "map": []}
    )
    assert "homeassistant" not in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_translations_missing(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    (addon_dir / "translations" / "en.yaml").unlink()
    assert "translations" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_translations_coverage_mismatch(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        files={
            "translations/en.yaml": yaml.safe_dump(
                {
                    "configuration": {"bar": {"name": "Bar"}},
                    "network": {"9999/tcp": "Nope."},
                },
                sort_keys=False,
            )
        },
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [
        f.message for f in findings if f.rule == "translations" and f.level == "error"
    ]
    assert any("foo" in message for message in messages)
    assert any("bar" in message for message in messages)
    assert any("9999/tcp" in message for message in messages)


def test_translation_entry_needs_name(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        files={
            "translations/en.yaml": yaml.safe_dump(
                {
                    "configuration": {"foo": {"description": "no name"}},
                    "network": {"8080/tcp": "Web."},
                },
                sort_keys=False,
            )
        },
    )
    assert "translations" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_icon_rules(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    (addon_dir / "icon.png").write_bytes(png_bytes(64, 64))
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    assert "icon" in error_rules(findings)

    (addon_dir / "icon.png").write_bytes(b"not a png at all, definitely not")
    assert "icon" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_changelog_entry_required(tmp_path):
    addon_dir = write_valid_addon(tmp_path, manifest={"version": "1.0.1"})
    assert "changelog" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_dockerfile_template_copy_must_resolve(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        files={
            "Dockerfile": (
                "FROM scratch\n"
                "COPY --from=templates ha_entrypoint.sh /ha_entrypoint.sh\n"
                "COPY --from=templates ha_does_not_exist.sh /x\n"
                "COPY ha_autoapps.sh /ha_autoapps.sh\n"
            )
        },
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [
        f.message for f in findings if f.rule == "dockerfile" and f.level == "error"
    ]
    assert any("ha_does_not_exist.sh" in message for message in messages)
    assert any(
        "ha_autoapps.sh" in message and "--from=templates" in message
        for message in messages
    )
    assert not any("ha_entrypoint.sh" in message for message in messages)


def test_build_json_coverage(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    (addon_dir / "build.json").write_text(
        json.dumps({"build_from": {"amd64": "base:1"}}), encoding="utf-8"
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    assert any(f.rule == "build" and "aarch64" in f.message for f in findings)

    (addon_dir / "build.json").unlink()
    assert "build" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_updater_json_rules(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    (addon_dir / "updater.json").write_text(
        json.dumps({"slug": "other", "tag_strategy": "nope", "source": "ftp"}),
        encoding="utf-8",
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    messages = [f.message for f in findings if f.rule == "updater"]
    assert any("slug" in message for message in messages)
    assert any("tag_strategy" in message for message in messages)
    assert any("source" in message for message in messages)
    assert any("upstream_repo" in message for message in messages)

    (addon_dir / "updater.json").unlink()
    assert "updater" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_apparmor_profile_name_must_match_slug(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        files={
            "apparmor.txt": (
                "#include <tunables/global>\n"
                "profile demo flags=(attach_disconnected,mediate_deleted) {\n"
                "}\n"
            )
        },
    )
    assert "apparmor" not in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))

    (addon_dir / "apparmor.txt").write_text(
        "profile other flags=(attach_disconnected,mediate_deleted) {\n}\n",
        encoding="utf-8",
    )
    assert "apparmor" in error_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def test_warnings_host_network_and_docs(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path,
        manifest={"host_network": True, "map": ["app_config:rw"]},
        files={"DOCS.md": "# Demo\n\nNo options documented here.\n"},
    )
    findings = lint.lint_addon(addon_dir, REPO_ROOT)
    assert "ports" in warning_rules(findings)
    assert "docs" in warning_rules(findings)
    assert error_rules(findings) == set()


def test_ingress_port_zero_warning(tmp_path):
    addon_dir = write_valid_addon(
        tmp_path, manifest={"ingress": True, "ingress_port": 0}
    )
    assert "ingress" in warning_rules(lint.lint_addon(addon_dir, REPO_ROOT))


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True
    )
    return result.stdout.strip()


def test_lint_changed_requires_version_bump_and_changelog(git_repo):
    repo = git_repo()
    addon_dir = write_valid_addon(repo)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "initial")
    base = _git(repo, "rev-parse", "HEAD")

    rootfs = addon_dir / "rootfs" / "etc" / "cont-init.d"
    rootfs.mkdir(parents=True)
    (rootfs / "99-run.sh").write_text("#!/bin/sh\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "runtime change")

    findings = lint.lint_changed(repo, base)
    rules = error_rules(findings)
    assert "version" in rules
    assert "changelog" in rules

    manifest = yaml.safe_load((addon_dir / "config.yaml").read_text(encoding="utf-8"))
    manifest["version"] = "1.0.1"
    (addon_dir / "config.yaml").write_text(
        yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8"
    )
    changelog = addon_dir / "CHANGELOG.md"
    changelog.write_text(
        "## 1.0.1 (2026-01-02)\n\n- Fix something.\n\n" + changelog.read_text(),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "bump")

    assert error_rules(lint.lint_changed(repo, base)) == set()


def test_lint_changed_ignores_docs_only_changes(git_repo):
    repo = git_repo()
    addon_dir = write_valid_addon(repo)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "initial")
    base = _git(repo, "rev-parse", "HEAD")

    (addon_dir / "DOCS.md").write_text(
        "# Demo\n\nUpdated `foo` docs.\n", encoding="utf-8"
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "docs")

    assert error_rules(lint.lint_changed(repo, base)) == set()


def test_cli_text_and_github_formats(tmp_path):
    addon_dir = write_valid_addon(tmp_path)
    ok = subprocess.run(
        [sys.executable, str(LINT_SCRIPT), str(addon_dir), "--repo", str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert ok.returncode == 0
    assert ok.stdout.strip().endswith("0 error(s), 0 warning(s)")

    (addon_dir / "config.yaml").write_text(
        yaml.safe_dump(
            {
                "name": "Demo",
                "slug": "demo",
                "version": "1.0.0",
                "description": "Demo",
                "arch": ["amd64"],
                "image": "ghcr.io/rezusnet/demo",
            }
        ),
        encoding="utf-8",
    )
    bad = subprocess.run(
        [
            sys.executable,
            str(LINT_SCRIPT),
            str(addon_dir),
            "--repo",
            str(tmp_path),
            "--format",
            "github",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert bad.returncode == 1
    assert "::error file=" in bad.stdout
