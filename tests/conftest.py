"""Shared pytest fixtures for the repository tooling tests."""

from __future__ import annotations

import json
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


MINIMAL_MANIFEST: dict[str, Any] = {
    "name": "Demo",
    "version": "1.0.0",
    "slug": "demo",
    "description": "A demo add-on",
    "arch": ["aarch64", "amd64"],
    "image": "ghcr.io/rezusnet/demo-{arch}",
    "map": ["app_config:rw", "media:rw"],
    "ports": {"8080/tcp": 8080},
    "options": {"foo": "bar"},
    "schema": {"foo": "str"},
}


@pytest.fixture
def addon_factory(
    tmp_path: Path,
) -> Callable[..., Path]:
    """Create an add-on directory with a manifest (and optional files)."""

    def create(
        name: str = "demo",
        manifest: dict[str, Any] | None = None,
        *,
        build: dict[str, Any] | None = None,
        files: dict[str, str] | None = None,
        config_name: str = "config.yaml",
    ) -> Path:
        addon_dir = tmp_path / name
        addon_dir.mkdir(parents=True, exist_ok=True)
        data = dict(MINIMAL_MANIFEST)
        if manifest:
            data.update(manifest)
        text = (
            yaml.safe_dump(data, sort_keys=False)
            if config_name.endswith((".yaml", ".yml"))
            else json.dumps(data)
        )
        (addon_dir / config_name).write_text(text, encoding="utf-8")
        if build is not None:
            (addon_dir / "build.json").write_text(json.dumps(build), encoding="utf-8")
        for rel_path, content in (files or {}).items():
            target = addon_dir / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        return addon_dir

    return create


@pytest.fixture
def git_repo(tmp_path: Path) -> Callable[[], Path]:
    """Create an empty git repository and return its path."""
    import subprocess

    def create() -> Path:
        repo = tmp_path / "repo"
        repo.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run(
            ["git", "config", "user.email", "test@example.com"], cwd=repo, check=True
        )
        subprocess.run(["git", "config", "user.name", "Test"], cwd=repo, check=True)
        return repo

    return create
