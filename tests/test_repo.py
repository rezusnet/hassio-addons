"""Sanity tests over the actual add-on directories in this repository."""

from __future__ import annotations

from pathlib import Path

from scripts import addon, supervisor

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_repository_addons_load():
    """Every add-on directory in the repository loads through the reader."""
    directories = addon.discover(REPO_ROOT)
    assert len(directories) >= 20

    slugs: set[str] = set()
    for directory in directories:
        loaded = addon.load(directory)
        assert loaded.slug == directory.name
        assert loaded.name
        assert loaded.description
        assert loaded.version
        assert set(loaded.arch) <= set(supervisor.ARCH_SUPPORTED)
        assert loaded.slug not in slugs
        slugs.add(loaded.slug)


def test_repository_addons_have_manifests_and_icons():
    for directory in addon.discover(REPO_ROOT):
        assert (directory / "config.yaml").is_file()
        assert (directory / "icon.png").is_file()
