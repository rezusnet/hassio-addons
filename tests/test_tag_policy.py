"""Tests for the updater tag policy (the accept/derive rules)."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TAG_POLICY_PATH = REPO_ROOT / ".github" / "scripts" / "tag_policy.py"


def _load_tag_policy():
    spec = importlib.util.spec_from_file_location("tag_policy", TAG_POLICY_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tag_policy = _load_tag_policy()


# Real tags from the repository's upstream projects.
REJECTED_BY_DEFAULT = (
    "v1.5.9rc2",  # python-style unhyphenated rc (lightrag)
    "v1.5.9rc1",
    "v1.3.0-preview.1",  # cli-rs preview tag (opencode)
    "develop-7.1.1.11035-ls284",  # radarr develop line
    "nightly",
    "1.0.0-beta.1",
    "v2.0.0-alpha",
)
ACCEPTED_BY_DEFAULT = (
    "v2.6.6",
    "v3.13.0",
    "1.1.0-r2-ls53",
    "RELEASE.2026-12-16T00-00-00Z",
    "softcover-v0.4.20.129",
)


def test_github_release_default_filter():
    for tag in ACCEPTED_BY_DEFAULT:
        assert tag_policy.acceptable(tag, source="github"), tag
    for tag in REJECTED_BY_DEFAULT:
        assert not tag_policy.acceptable(tag, source="github"), tag


def test_github_tags_source_uses_the_same_filters():
    for tag in REJECTED_BY_DEFAULT:
        assert not tag_policy.acceptable(tag, source="github_tags"), tag
    assert tag_policy.acceptable("v1.5.8", source="github_tags")


def test_include_prerelease_accepts_first_tag():
    assert tag_policy.acceptable(
        "v1.5.9rc2", source="github_tags", include_prerelease=True
    )
    assert tag_policy.acceptable("v1.5.9rc2", source="github", include_prerelease=True)


def test_major_and_minor_pins():
    assert tag_policy.acceptable("8.1.13", source="github", major="8")
    assert not tag_policy.acceptable("9.1.5", source="github", major="8")
    assert tag_policy.acceptable("3.2.29", source="dockerhub", minor="3.2")
    assert not tag_policy.acceptable("3.4.10", source="dockerhub", minor="3.2")
    assert tag_policy.acceptable("v3.2.29", source="github", minor="3.2")
    assert not tag_policy.acceptable("v3.4.10", source="github", minor="3.2")


def test_dockerhub_filtering():
    assert tag_policy.acceptable(
        "3.2.29-alpine", source="dockerhub", tag_filter="-alpine"
    )
    assert not tag_policy.acceptable(
        "3.4.10-cli", source="dockerhub", tag_filter="-alpine"
    )
    assert not tag_policy.acceptable(
        "3.2-lts-alpine", source="dockerhub", tag_filter="-alpine"
    )
    assert not tag_policy.acceptable(
        "latest-alpine", source="dockerhub", tag_filter="-alpine"
    )
    assert not tag_policy.acceptable(
        "3.2-alpine-dev", source="dockerhub", tag_filter="-alpine"
    )


def test_select_normalises_slash_prefixed_tags():
    selected = tag_policy.select(
        ["version/2026.5.3", "version/2026.6.0"],
        source="github",
    )
    assert selected == "2026.5.3"


def test_select_skips_rejected_and_returns_first_accepted():
    selected = tag_policy.select(
        ["v1.5.9rc2", "v1.5.9rc1", "v1.5.8"],
        source="github_tags",
    )
    assert selected == "v1.5.8"
    assert tag_policy.select(["v1.5.9rc2"], source="github_tags") is None


def test_select_dockerhub_returns_v_prefixed_version_without_filter_suffix():
    selected = tag_policy.select(
        ["3.4.10-alpine", "3.2.29-alpine"],
        source="dockerhub",
        tag_filter="-alpine",
        minor="3.2",
    )
    assert selected == "v3.2.29"


def test_config_version():
    assert tag_policy.config_version("v2.6.6") == "2.6.6"
    assert tag_policy.config_version("v2.6.6", suffix=".1") == "2.6.6.1"
    assert (
        tag_policy.config_version("10.11.8ubu2404-ls30", extract="semver") == "10.11.8"
    )
    assert (
        tag_policy.config_version("10.11.8ubu2404-ls30", extract="semver", suffix=".2")
        == "10.11.8.2"
    )


def test_tag_version():
    assert tag_policy.tag_version("v2.6.6") == "2.6.6"
    assert tag_policy.tag_version("v2.6.6", keep_v=True) == "v2.6.6"


def test_app_version():
    assert tag_policy.app_version("1.5.6-ls353", lsio=True) == "1.5.6"
    assert (
        tag_policy.app_version("10.11.8ubu2404-ls30", lsio=True, build_suffix=".1")
        == "10.11.8"
    )
    assert tag_policy.app_version("v2.6.6") == "2.6.6"
    assert tag_policy.app_version("2.6.6.1", build_suffix=".1") == "2.6.6"
    assert tag_policy.app_version("develop-7.1.1") == "7.1.1"


def _cli(stdin: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(TAG_POLICY_PATH), *args],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


def test_cli_filter():
    result = _cli("v1.5.9rc2\nv1.5.8\n", "filter", "--source", "github_tags")
    assert result.returncode == 0
    assert result.stdout.strip() == "v1.5.8"

    result = _cli("v1.5.9rc2\n", "filter", "--source", "github_tags")
    assert result.returncode == 1
    assert result.stdout.strip() == ""

    result = _cli("v1.5.9rc2\n", "filter", "--source", "github_tags", "--beta")
    assert result.returncode == 0
    assert result.stdout.strip() == "v1.5.9rc2"


def test_cli_filter_dash_leading_tag_filter():
    result = _cli(
        "3.4.10-alpine\n3.2.29-alpine\n",
        "filter",
        "--source",
        "dockerhub",
        "--tag-filter=-alpine",
        "--minor=3.2",
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "v3.2.29"


def test_release_notes_cli_uses_tag_policy_app_version():
    """release_notes.py must call app_version with the tag_policy signature."""
    script = REPO_ROOT / ".github" / "scripts" / "release_notes.py"
    result = subprocess.run(
        [
            sys.executable,
            str(script),
            "--repo",
            "invalid/nonexistent-repo-000",
            "--version",
            "v1.2.3",
            "--prev-version",
            "v1.2.2",
            "--lsio",
            "true",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert "Traceback" not in result.stderr
    assert result.returncode == 3


def test_cli_derive():
    result = _cli(
        "",
        "derive",
        "--tag",
        "v2.6.6",
        "--suffix",
        ".1",
        "--keep-v",
    )
    assert result.returncode == 0
    lines = result.stdout.strip().splitlines()
    assert "config_version=2.6.6.1" in lines
    assert "tag_version=v2.6.6" in lines
