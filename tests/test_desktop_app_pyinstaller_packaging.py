"""ET-062 packaging validation: a real PyInstaller onedir build, verified in isolation.

Unlike ``tests/test_desktop_app_resource_locator.py`` (which simulates a frozen layout
with synthetic fixture files), this module drives an actual ``pyinstaller desktop_app.spec``
build and points the real :class:`~desktop_app.resource_locator.ResourceLocator` at its
real output -- built and verified entirely under pytest's own ``tmp_path`` (already outside
the Repository source tree), never under the Repository's own ``build/``/``dist/``.

This is REQ-12213 frozen-packaging/resource-resolution verification only, per ADR-0012 D12
and ET-062's own Work Order: it does not claim a Windows 11 UI smoke test or any
binary-level end-to-end release acceptance.

Building a real onedir bundle takes tens of seconds, so this module does not run during a
routine ``python -m pytest -q``: every test here is skipped unless
``ET062_RUN_PYINSTALLER_BUILD=1`` is set in the environment, matching this Repository's
existing practice of gating slow, environment-dependent verification behind an explicit
opt-in (see ET-032/ET-033's acquisition-gated pattern) rather than baking it into the
default suite.
"""

from __future__ import annotations

import filecmp
import os
import subprocess
import sys
from pathlib import Path

import pytest

from desktop_app.resource_locator import REQUIRED_CONFIG_FILENAMES, ResourceLocator

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "desktop_app.spec"
CONFIG_DIR = ROOT / "config"

PROHIBITED_RESOURCE_DIR_NAMES = frozenset(
    {
        "war_pro",
        "schemas",
        "docs",
        "references",
        "spec",
        "adr",
        "tasks",
        "examples",
        "templates",
        "wheelhouse",
        "tests",
        ".git",
    }
)

RUN_BUILD = os.environ.get("ET062_RUN_PYINSTALLER_BUILD") == "1"

pytestmark = pytest.mark.skipif(
    not RUN_BUILD,
    reason=(
        "Packaging validation builds a real PyInstaller onedir bundle; opt in with "
        "ET062_RUN_PYINSTALLER_BUILD=1 (see ET-062 Execution Record for the exact command "
        "and evidence this session already captured)."
    ),
)


@pytest.fixture(scope="module")
def onedir_bundle(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Build ``desktop_app.spec`` in onedir mode entirely under pytest's own tmp path.

    ``distpath``/``workpath`` are both outside the Repository source tree by construction
    (pytest's base temp directory), satisfying the "isolated temporary directory" packaging
    validation requirement without a separate copy step.
    """

    isolated_root = tmp_path_factory.mktemp("et062-onedir-build")
    dist_path = isolated_root / "dist"
    work_path = isolated_root / "build"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            str(SPEC_PATH),
            "--noconfirm",
            "--clean",
            "--distpath",
            str(dist_path),
            "--workpath",
            str(work_path),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    bundle_dir = dist_path / "WAR Pro"
    assert bundle_dir.is_dir()
    return bundle_dir


def _exe_path(bundle_dir: Path) -> Path:
    exe_path = bundle_dir / "WAR Pro.exe"
    assert exe_path.is_file()
    return exe_path


def test_the_bundle_does_not_depend_on_the_repository_source_tree(onedir_bundle: Path) -> None:
    assert not onedir_bundle.is_relative_to(ROOT)


def test_the_frozen_resource_locator_resolves_all_four_required_config_files(
    onedir_bundle: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    exe_path = _exe_path(onedir_bundle)

    # Resolution must not depend on the process's current working directory: verify from a
    # neutral directory that is neither the Repository root nor the bundle directory.
    monkeypatch.chdir(onedir_bundle.parent)
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.delattr(sys, "_MEIPASS", raising=False)
    monkeypatch.setattr(sys, "executable", str(exe_path), raising=False)

    locator = ResourceLocator()
    config_dir = locator.config_dir()

    assert config_dir.is_relative_to(onedir_bundle)
    for filename in REQUIRED_CONFIG_FILENAMES:
        resolved = locator.config_path(filename)
        assert resolved.is_file()


def test_the_four_frozen_config_files_are_byte_identical_to_the_repository_source(
    onedir_bundle: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    exe_path = _exe_path(onedir_bundle)
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.delattr(sys, "_MEIPASS", raising=False)
    monkeypatch.setattr(sys, "executable", str(exe_path), raising=False)

    locator = ResourceLocator()
    for filename in REQUIRED_CONFIG_FILENAMES:
        frozen_path = locator.config_path(filename)
        source_path = CONFIG_DIR / filename
        assert filecmp.cmp(frozen_path, source_path, shallow=False), filename


def test_the_bundle_contains_no_prohibited_repository_resource_directories(
    onedir_bundle: Path,
) -> None:
    found = {
        path.name.lower()
        for path in onedir_bundle.rglob("*")
        if path.is_dir() and path.name.lower() in PROHIBITED_RESOURCE_DIR_NAMES
    }
    assert found == set()
