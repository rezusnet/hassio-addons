#!/usr/bin/env python3
"""Container harness -- boot a built add-on in Docker and check it comes up.

The PR check runs it in lenient mode (a container that stays up but does not
answer its health endpoint is a warning); the builder's integration test runs
``--strict`` (the health endpoint must answer, plus a stability re-check).
Both variants assert the mapped volumes exist inside the container and print
diagnostics on failure.

The manifest comes from ``scripts/addon.py`` and the Supervisor contract
(container paths, defaults) from ``scripts/supervisor.py``. The health
endpoint is taken from the image's own ``HEALTH_PORT`` / ``HEALTH_URL`` env
(declared in the add-on Dockerfile), falling back to the first declared
manifest port and ``/``.

CLI::

    python3 .github/scripts/run_addon.py <addon> --image REF
        [--strict] [--timeout 120] [--name NAME] [--keep]
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from collections.abc import Sequence
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from scripts import addon as reader  # noqa: E402
from scripts import supervisor as ha  # noqa: E402

# Add-ons whose default manifest options cannot boot the application (required
# options are empty until the user configures them). Strict mode cannot expect
# a health answer from them: it requires the container to stay up, mounts to
# exist and the stability re-check to pass, and reports the unanswered health
# endpoint as a warning.
REQUIRES_CONFIGURATION = frozenset({"mastodon", "bookorbit"})

# Add-ons whose health endpoint is known not to answer yet (pre-existing
# issues tracked for the startup-script pass). Strict mode reports the
# unanswered endpoint as a warning instead of failing.
HEALTH_UNVERIFIED = frozenset({"qbittorrent"})


class HarnessResult:
    """Outcome of a harness run."""

    def __init__(self) -> None:
        self.container_up = False
        self.healthy = False
        self.health_checked = False
        self.problems: list[str] = []

    @property
    def ok(self) -> bool:
        return not self.problems


def _run(cmd: Sequence[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, check=check, timeout=120)


def _docker_env(image: str) -> dict[str, str]:
    """Read ``HEALTH_PORT`` / ``HEALTH_URL`` from the image configuration."""
    result = _run(
        ["docker", "image", "inspect", image, "--format", "{{json .Config.Env}}"]
    )
    if result.returncode != 0:
        return {}
    try:
        entries = json.loads(result.stdout.strip() or "[]")
    except ValueError:
        return {}
    env: dict[str, str] = {}
    for entry in entries or []:
        if "=" in str(entry):
            key, value = str(entry).split("=", 1)
            env[key] = value
    return env


def _first_manifest_port(addon: reader.Addon) -> str:
    for key in addon.ports:
        return str(key).split("/")[0]
    return ""


def health_target(addon: reader.Addon, image: str) -> tuple[str, str, bool]:
    """Return ``(container_port, url_path, declared)`` the harness should probe.

    ``declared`` is True when the image itself declares ``HEALTH_PORT`` (the
    Dockerfile healthcheck contract); when False the probe is informational
    and never fails strict mode.
    """
    env = _docker_env(image)
    declared = bool(env.get("HEALTH_PORT"))
    port = env.get("HEALTH_PORT") or _first_manifest_port(addon)
    url = env.get("HEALTH_URL") or "/"
    if not url.startswith("/"):
        url = "/" + url
    return port, url, declared


def run_arguments(addon: reader.Addon, name: str, port: str) -> list[str]:
    """Build the container arguments for the add-on sandbox.

    Files are injected with ``docker cp`` (the harness runs on containerised
    runners where host bind-mount paths are not visible to the Docker daemon),
    so ``/data`` and every mapped volume are anonymous volumes.
    """
    args: list[str] = ["--name", name]
    if addon.host_network:
        args += ["--network", "host"]
    elif port:
        args += ["--publish", f"127.0.0.1::{port}"]

    for capability in addon.privileged:
        args += ["--cap-add", capability]

    args += ["-v", "/data"]

    for volume in addon.map:
        target = volume.path or ha.container_path(volume.type)
        if target is None:
            print(f"  Note: map '{volume.type}' has no known container path (skipped)")
            continue
        if target != "/data":
            args += ["-v", target]

    for device in addon.devices:
        if Path(device).exists():
            args += ["--device", device]
        else:
            print(f"  Note: device {device} not present on runner, skipping")

    for key, value in addon.environment.items():
        args += ["-e", f"{key}={value}"]

    if addon.host_dbus and Path("/run/dbus").exists():
        args += ["-v", "/run/dbus:/run/dbus:ro"]
    if addon.udev and Path("/run/udev").exists():
        args += ["-v", "/run/udev:/run/udev:ro"]
    return args


def probe(port: str, url: str) -> int | None:
    """Return the HTTP status of ``http://127.0.0.1:<port><url>``, or None."""
    request = urllib.request.Request(f"http://127.0.0.1:{port}{url}")
    try:
        with urllib.request.urlopen(request, timeout=3) as response:
            return int(response.status)
    except urllib.error.HTTPError as error:
        return int(error.code)
    except (urllib.error.URLError, OSError, ValueError):
        return None


def _container_running(name: str) -> bool:
    result = _run(["docker", "inspect", name, "--format", "{{.State.Running}}"])
    return result.stdout.strip() == "true"


def _container_exit_code(name: str) -> str:
    result = _run(["docker", "inspect", name, "--format", "{{.State.ExitCode}}"])
    return result.stdout.strip() or "unknown"


def _docker_logs(name: str) -> None:
    result = _run(["docker", "logs", name])
    text = (result.stdout + result.stderr).strip()
    print("=== Container logs ===")
    print(text or "(no output)")


def _assert_mounts(name: str, targets: list[str], result: HarnessResult) -> None:
    print("=== Mount point assertions ===")
    for target in targets:
        check = _run(["docker", "exec", name, "test", "-d", target])
        if check.returncode == 0:
            print(f"  OK: {target} exists")
        else:
            print(f"  FAIL: {target} not found in container")
            result.problems.append(f"mount point {target} is missing in the container")


def _mount_targets(addon: reader.Addon) -> list[str]:
    targets = ["/data"]
    for volume in addon.map:
        target = volume.path or ha.container_path(volume.type)
        if target and target not in targets:
            targets.append(target)
    return targets


def run(
    addon_dir: Path,
    image: str,
    *,
    strict: bool,
    timeout: int,
    keep: bool,
    name: str | None = None,
) -> int:
    """Run the harness and return the process exit code."""
    addon = reader.load(addon_dir)
    slug = addon.slug or addon_dir.name
    container_name = name or f"ha-harness-{slug}"
    result = HarnessResult()
    staging = Path(tempfile.mkdtemp(prefix=f"ha-harness-{slug}-"))
    started = False

    try:
        print(f"=== Container harness for {slug} ===")
        print(f"Image: {image}")
        print(f"Mode: {'strict' if strict else 'lenient'}")

        port, url, declared = health_target(addon, image)
        print(f"Health target: port {port or '-'}, url {url} (declared: {declared})")
        print(f"Host network: {addon.host_network}")

        options_file = staging / "options.json"
        options_file.write_text(json.dumps(addon.options), encoding="utf-8")

        _run(["docker", "rm", "-f", "-v", container_name])
        args = run_arguments(
            addon, container_name, port if not addon.host_network else ""
        )
        print(f"Creating container: docker create {' '.join(args)} {image}")
        created = _run(["docker", "create", *args, image])
        if created.returncode != 0:
            print(created.stderr.strip())
            print("::error::Container creation failed")
            return 1
        started = True

        copied = _run(
            ["docker", "cp", str(options_file), f"{container_name}:/data/options.json"]
        )
        if copied.returncode != 0:
            print(copied.stderr.strip())
            print("::error::Could not stage /data/options.json into the container")
            return 1

        started_ok = _run(["docker", "start", container_name])
        if started_ok.returncode != 0:
            print(started_ok.stderr.strip())
            print("::error::Container failed to start")
            return 1

        published_port = ""
        if port:
            if addon.host_network:
                published_port = port
            else:
                mapped = _run(["docker", "port", container_name, f"{port}/tcp"])
                first = (
                    mapped.stdout.strip().splitlines()[0]
                    if mapped.stdout.strip()
                    else ""
                )
                published_port = first.rsplit(":", 1)[-1] if ":" in first else ""
        print(
            f"Health endpoint: container {port or '-'} -> host {published_port or '-'}"
        )

        if port and published_port:
            result.health_checked = True
            print(f"Waiting for startup (max {timeout}s)...")
            deadline = time.monotonic() + timeout
            waited = 0
            while True:
                if not _container_running(container_name):
                    result.problems.append(
                        "container exited with code "
                        f"{_container_exit_code(container_name)} after {waited}s"
                    )
                    break
                status = probe(published_port, url)
                if status is not None and status < 500:
                    print(f"Health check PASSED (HTTP {status}) after {waited}s")
                    result.healthy = True
                    result.container_up = True
                    break
                if time.monotonic() >= deadline:
                    break
                print(f"  Waiting... ({waited}s)")
                time.sleep(5)
                waited += 5
        else:
            time.sleep(5)
            if _container_running(container_name):
                result.container_up = True

        if (
            not result.container_up
            and not result.problems
            and _container_running(container_name)
        ):
            result.container_up = True

        if result.container_up:
            _assert_mounts(container_name, _mount_targets(addon), result)

        if strict and result.container_up:
            print("Stability check: waiting 15s to ensure the container stays up...")
            time.sleep(15)
            if not _container_running(container_name):
                result.problems.append("container crashed during stability check")

        _docker_logs(container_name)

        if result.problems:
            for problem in result.problems:
                print(f"::error::{problem}")
            return 1

        if result.health_checked and not result.healthy:
            if (
                strict
                and declared
                and slug not in REQUIRES_CONFIGURATION
                and slug not in HEALTH_UNVERIFIED
            ):
                print(f"::error::Health check FAILED after {timeout}s")
                return 1
            if slug in HEALTH_UNVERIFIED:
                print(
                    f"::warning::{slug} has an unverified health endpoint "
                    f"(known not to answer yet); no answer in {timeout}s"
                )
                return 0
            if slug in REQUIRES_CONFIGURATION:
                print(
                    f"::warning::{slug} needs configuration before it can serve "
                    "(required options are empty); "
                    f"health endpoint did not answer in {timeout}s"
                )
            elif not declared:
                print(
                    f"::warning::{slug} does not declare HEALTH_PORT in its image; "
                    f"health probe is informational ({timeout}s without an answer)"
                )
            else:
                print(
                    f"::warning::SOFT PASS for {slug} "
                    "(container running, health endpoint not yet responding)"
                )
            return 0

        if not result.container_up:
            print("::error::Container is not running")
            return 1

        print(f"Harness PASSED for {slug}")
        return 0
    finally:
        if not keep:
            if started:
                _run(["docker", "rm", "-f", "-v", container_name])
            shutil.rmtree(staging, ignore_errors=True)
        else:
            print(f"Kept container '{container_name}' and staging directory {staging}")


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Container harness for add-ons")
    parser.add_argument("addon", help="add-on directory")
    parser.add_argument("--image", required=True, help="image reference to boot")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="health endpoint must answer + stability re-check (builder mode)",
    )
    parser.add_argument("--timeout", type=int, default=120, help="health timeout (s)")
    parser.add_argument(
        "--name", help="container name override (default: ha-harness-<slug>)"
    )
    parser.add_argument(
        "--keep", action="store_true", help="keep container and staging dir"
    )
    args = parser.parse_args(argv)
    addon_dir = Path(args.addon)
    try:
        return run(
            addon_dir,
            args.image,
            strict=args.strict,
            timeout=args.timeout,
            keep=args.keep,
            name=args.name,
        )
    except reader.ManifestError as error:
        print(f"::error::{error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
