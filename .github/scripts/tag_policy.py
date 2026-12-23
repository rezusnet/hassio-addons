#!/usr/bin/env python3
"""Tag policy -- the single implementation of the updater's accept/derive rules.

Rules deciding whether an upstream tag is an acceptable release and what
version it denotes live here, not in the shell fetchers: the updater owns the
I/O (GitHub / Docker Hub API calls, registry verification, file writes), this
module owns the policy.

CLI (used by ``updater.sh``)::

    # stdin: candidate tag names, one per line -> prints the selected version
    tag_policy.py filter --source github|github_tags|dockerhub \
        [--beta] [--major N] [--minor N.M] [--tag-filter S]

    # prints config_version=<v> and tag_version=<v>
    tag_policy.py derive --tag v2.6.6 [--extract semver] [--keep-v] [--suffix .1]

Importable: :func:`acceptable`, :func:`select`, :func:`config_version`,
:func:`tag_version`, :func:`app_version` (also used by ``release_notes.py``).
"""

from __future__ import annotations

import argparse
import re
import sys
from collections.abc import Iterable, Sequence

_HYPHEN_PRERELEASE = re.compile(r"-(rc|beta|alpha|dev|pre)", re.IGNORECASE)
_UNHYPHENATED_RC = re.compile(r"[0-9]rc[0-9]+", re.IGNORECASE)
_DEVELOP_PREFIX = re.compile(r"^(develop|dev)", re.IGNORECASE)
_NIGHTLY_PREFIX = re.compile(r"^nightly", re.IGNORECASE)
_DOCKERHUB_PRERELEASE = re.compile(r"dev|rc|beta|alpha|lts", re.IGNORECASE)
_SEMVER_CORE = re.compile(r"^\d+\.\d+\.\d+")

SOURCES = ("github", "github_tags", "dockerhub")


def normalize(tag: str) -> str:
    """Strip a path prefix (``version/2026.5.3`` -> ``2026.5.3``)."""
    return tag.strip().rsplit("/", 1)[-1]


def acceptable(
    tag: str,
    *,
    source: str = "github",
    include_prerelease: bool = False,
    major: str | None = None,
    minor: str | None = None,
    tag_filter: str | None = None,
) -> bool:
    """Return True when ``tag`` is an acceptable upstream release."""
    name = normalize(tag)
    if not name:
        return False

    if source == "dockerhub":
        if include_prerelease:
            return True
        if _DOCKERHUB_PRERELEASE.search(name):
            return False
        if tag_filter and tag_filter not in name:
            return False
        base = name.split(tag_filter)[0] if tag_filter else name
        if not _SEMVER_CORE.match(base):
            return False
        if major:
            match = re.match(r"v?(\d+)", name)
            if match and match.group(1) != major:
                return False
        if minor:
            match = re.match(r"v?(\d+\.\d+)", name)
            if match and match.group(1) != minor:
                return False
        return True

    if include_prerelease:
        return True
    if _HYPHEN_PRERELEASE.search(name):
        return False
    if _UNHYPHENATED_RC.search(name):
        return False
    if _DEVELOP_PREFIX.match(name):
        return False
    if _NIGHTLY_PREFIX.match(name):
        return False
    version = name.removeprefix("v")
    if major and version.split(".", 1)[0] != major:
        return False
    if minor:
        match = re.match(r"(\d+\.\d+)", version)
        if match is None or match.group(1) != minor:
            return False
    return True


def select(
    tags: Iterable[str],
    *,
    source: str = "github",
    include_prerelease: bool = False,
    major: str | None = None,
    minor: str | None = None,
    tag_filter: str | None = None,
) -> str | None:
    """Return the first acceptable tag as a version string, or None.

    The returned version keeps the tag's ``v`` prefix for the GitHub sources;
    Docker Hub versions are normalised to ``v<semver>`` (the tag filter suffix
    stripped), matching what the updater stores in ``upstream_version``.
    """
    for tag in tags:
        if not acceptable(
            tag,
            source=source,
            include_prerelease=include_prerelease,
            major=major,
            minor=minor,
            tag_filter=tag_filter,
        ):
            continue
        name = normalize(tag)
        if source == "dockerhub":
            if tag_filter:
                name = name.split(tag_filter)[0]
            return "v" + name.lstrip("v")
        return name
    return None


def config_version(tag: str, *, extract: str = "", suffix: str = "") -> str:
    """Derive the ``config.yaml`` version from an upstream tag."""
    version = normalize(tag).lstrip("v")
    if extract == "semver":
        match = _SEMVER_CORE.match(version)
        if match:
            version = match.group(0)
    return f"{version}{suffix}" if suffix else version


def tag_version(tag: str, *, keep_v: bool = False) -> str:
    """Derive the image tag version from an upstream tag."""
    name = normalize(tag)
    return name if keep_v else name.lstrip("v")


def app_version(version: str, *, lsio: bool = False, build_suffix: str = "") -> str:
    """Extract the *application* version from a tracked upstream version.

    * LSIO images ("1.5.6-ls353", "5.2.2_v2.0.13-ls464"): the leading numeric core.
    * direct tracking: the whole version, minus a local build suffix and any
      leading "v" / "develop-" noise.
    """
    value = (version or "").strip()
    value = re.sub(r"^develop[-_]", "", value, flags=re.IGNORECASE)
    if build_suffix and value.endswith(build_suffix):
        value = value[: -len(build_suffix)]
    if lsio:
        match = re.search(r"\d+(?:\.\d+)+", value)
        return match.group(0) if match else value
    return value.lstrip("vV")


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Updater tag policy")
    sub = parser.add_subparsers(dest="command", required=True)

    filter_cmd = sub.add_parser("filter", help="select a version from stdin tags")
    filter_cmd.add_argument("--source", choices=SOURCES, default="github")
    filter_cmd.add_argument("--beta", action="store_true")
    filter_cmd.add_argument("--major")
    filter_cmd.add_argument("--minor")
    filter_cmd.add_argument("--tag-filter", dest="tag_filter")

    derive_cmd = sub.add_parser("derive", help="derive config/tag versions")
    derive_cmd.add_argument("--tag", required=True)
    derive_cmd.add_argument("--extract", default="")
    derive_cmd.add_argument("--keep-v", action="store_true")
    derive_cmd.add_argument("--suffix", default="")

    args = parser.parse_args(argv)

    if args.command == "filter":
        tags = [line.strip() for line in sys.stdin if line.strip()]
        selected = select(
            tags,
            source=args.source,
            include_prerelease=args.beta,
            major=args.major or None,
            minor=args.minor or None,
            tag_filter=args.tag_filter or None,
        )
        if selected is None:
            return 1
        print(selected)
        return 0

    print(
        f"config_version={config_version(args.tag, extract=args.extract, suffix=args.suffix)}"
    )
    print(f"tag_version={tag_version(args.tag, keep_v=args.keep_v)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
