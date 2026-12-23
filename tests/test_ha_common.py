"""Tests for the runtime HA integration module (.templates/ha_common.sh)."""

from __future__ import annotations

import json
import os
import stat
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HA_COMMON = REPO_ROOT / ".templates" / "ha_common.sh"

STUBS = r"""
set -e
bashio::log.info() { :; }
bashio::log.warning() { :; }
bashio::log.blue() { :; }
bashio::log.notice() { :; }
bashio::exit.nok() { echo "NOK:$*" >&2; exit 1; }
bashio::supervisor.ping() { return 1; }
_opt() { printf '%s' "${TEST_OPTIONS:-{\}}" | jq -r --arg k "$1" '.[$k] // empty'; }
bashio::config.has_value() { [ -n "$(_opt "$1")" ]; }
bashio::config() { _opt "$1"; }
bashio::config.true() { [ "$(_opt "$1")" = "true" ]; }
. "__HA_COMMON__"
"""


def run_ha(
    script: str, env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    prelude = STUBS.replace("__HA_COMMON__", str(HA_COMMON))
    full_env = dict(os.environ, **(env or {}))
    full_env.pop("TZ", None)
    return subprocess.run(
        ["bash", "-c", prelude + script],
        capture_output=True,
        text=True,
        check=False,
        env=full_env,
    )


def test_option_exports_value_and_bool1():
    result = run_ha(
        'ha::option MY_VAR foo; echo "v=$MY_VAR"; '
        'ha::option FLAG flag --bool1; echo "f=$FLAG"; '
        'ha::option MISSING nope; echo "m=${MISSING:-unset}"',
        {"TEST_OPTIONS": json.dumps({"foo": "bar", "flag": True})},
    )
    assert result.returncode == 0, result.stderr
    assert "v=bar" in result.stdout
    assert "f=1" in result.stdout
    assert "m=unset" in result.stdout


def test_require_aborts_when_missing():
    result = run_ha('ha::require foo "foo is required"', {"TEST_OPTIONS": "{}"})
    assert result.returncode != 0
    assert "NOK:foo is required" in result.stderr

    ok = run_ha(
        'ha::require foo "foo is required"; echo ok',
        {"TEST_OPTIONS": json.dumps({"foo": "x"})},
    )
    assert ok.returncode == 0
    assert "ok" in ok.stdout


def test_apply_tz_exports_timezone():
    result = run_ha(
        'ha::apply_tz; echo "tz=${TZ:-unset}"',
        {"TEST_OPTIONS": json.dumps({"TZ": "Europe/Bucharest"})},
    )
    assert result.returncode == 0, result.stderr
    assert "tz=Europe/Bucharest" in result.stdout


def test_env_vars_applies_tsv_pairs(tmp_path):
    options = tmp_path / "options.json"
    options.write_text(
        json.dumps(
            {
                "env_vars": [
                    {"name": "ALPHA", "value": "1"},
                    {"name": "BETA", "value": "two=2"},
                ]
            }
        ),
        encoding="utf-8",
    )
    result = run_ha(
        'ha::env_vars; echo "a=$ALPHA b=$BETA"',
        {"HA_OPTIONS_JSON": str(options)},
    )
    assert result.returncode == 0, result.stderr
    assert "a=1 b=two=2" in result.stdout


def test_secret_generates_persists_and_reuses(tmp_path):
    secret_file = tmp_path / "secrets" / "MY_SECRET"
    script = (
        f'ha::secret MY_SECRET my_secret --length 32 --file "{secret_file}"; '
        'echo "len=${#MY_SECRET}"'
    )
    first = run_ha(script, {"TEST_OPTIONS": "{}"})
    assert first.returncode == 0, first.stderr
    assert "len=64" in first.stdout
    assert secret_file.is_file()
    assert stat.S_IMODE(secret_file.stat().st_mode) == 0o600
    stored = secret_file.read_text(encoding="utf-8")

    second = run_ha(script, {"TEST_OPTIONS": "{}"})
    assert second.returncode == 0, second.stderr
    assert secret_file.read_text(encoding="utf-8") == stored

    configured = run_ha(
        script, {"TEST_OPTIONS": json.dumps({"my_secret": "explicit-value-123456"})}
    )
    assert configured.returncode == 0, configured.stderr
    assert secret_file.read_text(encoding="utf-8") == stored


def test_secret_min_length_enforced(tmp_path):
    result = run_ha(
        f'ha::secret MY_SECRET my_secret --min 16 --file "{tmp_path / "s"}"; echo ok',
        {"TEST_OPTIONS": json.dumps({"my_secret": "short"})},
    )
    assert result.returncode != 0
    assert "at least 16 characters" in result.stderr


def test_export_options_is_noop_without_supervisor():
    """Outside Supervisor-managed execution ha::export_options does nothing."""
    result = run_ha("ha::export_options; echo ok")
    assert result.returncode == 0, result.stderr
    assert "ok" in result.stdout
