"""ET-063 Windows 11 frozen executable subprocess smoke validation.

Unlike ``tests/test_desktop_app_pyinstaller_packaging.py`` (ET-062), which points the real
``ResourceLocator`` at a real onedir bundle by monkeypatching ``sys.frozen``/``sys._MEIPASS``
on the **pytest-hosting interpreter**, this module launches the built ``WAR Pro.exe`` as its
own, real OS subprocess and observes it only from the outside. No attribute of the child
process's own ``sys`` module is ever read or written by this module -- that is not possible
from outside the process without adding a new, product-only diagnostic seam, which this
Repository's own governing instruction for ET-063 forbids introducing.

What "success" means here, and why each piece is evidence rather than assumption:

- **A real subprocess, not an import.** ``subprocess.Popen([str(exe_path)], ...)`` starts the
  frozen executable as an independent OS process. This module never imports
  ``desktop_app.shell`` or ``desktop_app.__main__`` to simulate the entry point.
- **GUI-readiness evidence doubles as resource-resolution evidence.**
  ``desktop_app.shell.composition.main`` composes ``ApplicationServices`` -- which
  constructs ``AnalysisService()``, which resolves its config directory through
  ``ResourceLocator`` -- strictly *before* any ``Tk`` root or window is created (see
  ``composition.py``'s own docstring: "services are composed before any GUI object exists").
  A top-level window titled ``"WAR Pro"`` therefore cannot exist unless that resolution
  already succeeded. This module treats the window's appearance as structural proof of
  successful frozen resource resolution, without reading the child process's memory.
- **Clean exit through the existing, unmodified production lifecycle.**
  ``MainWindow.start()`` is exactly ``self._root.mainloop()``, and no ``WM_DELETE_WINDOW``
  protocol override exists anywhere in ``desktop_app/shell/main_window.py`` or
  ``composition.py`` -- Tk's own default handler (``destroy()``) is what runs when the
  window is closed, exactly as it would if a user clicked the title bar's close control or
  pressed Alt+F4. Sending a native ``WM_CLOSE`` message to the window's own handle
  (``user32.PostMessageW``, by window handle, not by screen coordinate) triggers that same,
  real, already-existing path -- not a new one, and not a test-only shortcut. This is
  disclosed explicitly: it is a legitimate external signal, not UI-automation clicking and
  not a process kill. ``main()`` returns ``EXIT_OK`` (0) once ``mainloop()`` returns, and
  ``desktop_app/__main__.py`` turns that into the process's own exit code.
- **Kill is cleanup, never evidence.** If the process does not exit on its own within the
  timeout after receiving ``WM_CLOSE``, the test fails outright. The ``finally`` block below
  may still terminate a hung process so this test run does not leak one, but that branch is
  only ever reached after the pass-path assertions have already failed -- it is never
  treated as, or substituted for, evidence of a successful clean exit.

Disclosed limitation: this module cannot observe the child process's own ``sys.frozen`` or
``sys._MEIPASS`` values directly (doing so would require adding a new product-only
diagnostic hook, which is out of scope). The evidence used instead -- real subprocess
identity, on-disk bundle structure, GUI-lifecycle readiness, and a clean, zero-exit-code
shutdown through the application's own existing close path -- is external and non-invasive,
per this module's own governing Work Order.

Building and launching a real onedir bundle takes real time and only makes sense on
Windows, so every test here is skipped unless both conditions hold: the host platform is
``win32`` and ``ET063_RUN_WINDOWS_SMOKE_TEST=1`` is set in the environment. This is a
dedicated, ET-063-only opt-in flag -- distinct from ET-062's own
``ET062_RUN_PYINSTALLER_BUILD``, which this module does not read or set.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "desktop_app.spec"

RUN_SMOKE_TEST = os.environ.get("ET063_RUN_WINDOWS_SMOKE_TEST") == "1"

pytestmark = [
    pytest.mark.skipif(
        sys.platform != "win32",
        reason=(
            "ET-063 launches a real PyInstaller-built Windows executable as an OS "
            "subprocess and closes it via a native WM_CLOSE message; this is only "
            "meaningful on win32."
        ),
    ),
    pytest.mark.skipif(
        not RUN_SMOKE_TEST,
        reason=(
            "ET-063 builds a real PyInstaller onedir bundle and launches it as its own "
            "OS process; opt in with ET063_RUN_WINDOWS_SMOKE_TEST=1 (see the ET-063 "
            "Execution Record for the exact command and captured evidence)."
        ),
    ),
]

if sys.platform == "win32":  # pragma: no cover - exercised only under the opt-in flag
    import ctypes
    from ctypes import wintypes

    user32 = ctypes.windll.user32
else:  # pragma: no cover - import-time safety on non-Windows collection
    user32 = None  # type: ignore[assignment]

WINDOW_TITLE = "WAR Pro"
"""Kept as a literal, not imported from ``desktop_app.shell.main_window``, so that this
module's only interaction with the product is external process/window observation --
never a Python-level import of the Shell into this test's own process."""

WM_CLOSE = 0x0010

REQUIRED_CONFIG_FILENAMES = (
    "decision_weights.yaml",
    "evidence_lifetime.yaml",
    "extraction_rules.yaml",
    "source_trust.yaml",
)

BUILD_TIMEOUT_SECONDS = 600
WINDOW_APPEAR_TIMEOUT_SECONDS = 30.0
CLEAN_EXIT_TIMEOUT_SECONDS = 15.0
WINDOW_GONE_TIMEOUT_SECONDS = 5.0
_POLL_INTERVAL_SECONDS = 0.25


@pytest.fixture(scope="module")
def onedir_bundle(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Build ``desktop_app.spec`` in onedir mode entirely under pytest's own tmp path.

    Mirrors ET-062's own ``onedir_bundle`` fixture pattern (``tests/test_desktop_app_pyinstaller_packaging.py``):
    ``--distpath``/``--workpath`` are both outside the Repository source tree by
    construction (pytest's base temp directory), so no build or runtime artifact ever
    touches ``ROOT``.
    """

    isolated_root = tmp_path_factory.mktemp("et063-onedir-build")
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
        timeout=BUILD_TIMEOUT_SECONDS,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    bundle_dir = dist_path / "WAR Pro"
    assert bundle_dir.is_dir()
    exe_path = bundle_dir / "WAR Pro.exe"
    assert exe_path.is_file()
    return bundle_dir


def _find_window_by_pid(pid: int, title: str, timeout: float) -> Optional[int]:
    """Poll for a visible top-level window owned by ``pid`` with exactly this ``title``.

    Implemented with ``ctypes`` against ``user32.dll`` only -- no coordinate, no mouse
    event, no image recognition. ``GetWindowThreadProcessId`` ties the match to the exact
    subprocess this test itself launched, so a stray, unrelated window that happens to
    share the title cannot produce a false positive.
    """

    found: list[int] = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def _enum_proc(hwnd: int, _lparam: int) -> bool:
        owner_pid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(owner_pid))
        if owner_pid.value != pid:
            return True
        if not user32.IsWindowVisible(hwnd):
            return True
        length = user32.GetWindowTextLengthW(hwnd)
        if length == 0:
            return True
        buffer = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buffer, length + 1)
        if buffer.value == title:
            found.append(hwnd)
            return False
        return True

    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        found.clear()
        user32.EnumWindows(_enum_proc, 0)
        if found:
            return found[0]
        time.sleep(_POLL_INTERVAL_SECONDS)
    return None


def test_the_onedir_bundle_contains_the_required_packaged_config_files(
    onedir_bundle: Path,
) -> None:
    """Filesystem-level, external evidence that the required resources were packaged.

    Complements (does not replace) the GUI-readiness-implies-resolution-succeeded argument
    documented at module level: this check reads only the built bundle's own directory
    structure on disk, never the running process's memory.
    """

    internal_config = onedir_bundle / "_internal" / "config"
    assert internal_config.is_dir(), sorted(p.name for p in onedir_bundle.iterdir())
    for filename in REQUIRED_CONFIG_FILENAMES:
        assert (internal_config / filename).is_file(), filename


def test_the_frozen_executable_launches_reaches_gui_and_exits_cleanly(
    onedir_bundle: Path, tmp_path_factory: pytest.TempPathFactory
) -> None:
    exe_path = onedir_bundle / "WAR Pro.exe"

    launch_cwd = tmp_path_factory.mktemp("et063-launch-cwd")
    assert not launch_cwd.is_relative_to(ROOT), "the launch cwd must not be the Repository root"

    print(f"[ET-063] bundle_dir={onedir_bundle}")
    print(f"[ET-063] exe_path={exe_path}")
    print(f"[ET-063] launch_cwd={launch_cwd}")

    process = subprocess.Popen([str(exe_path)], cwd=str(launch_cwd))
    print(f"[ET-063] subprocess pid={process.pid}")
    try:
        hwnd = _find_window_by_pid(process.pid, WINDOW_TITLE, WINDOW_APPEAR_TIMEOUT_SECONDS)
        print(f"[ET-063] window handle found: hwnd={hwnd}")
        assert hwnd is not None, (
            f"the frozen executable (pid={process.pid}) did not present a visible "
            f"top-level window titled {WINDOW_TITLE!r} within "
            f"{WINDOW_APPEAR_TIMEOUT_SECONDS}s. Because desktop_app.shell.composition.main "
            "composes application services -- and therefore resolves packaged config "
            "resources through ResourceLocator -- strictly before creating any window, a "
            "window never appearing here would mean startup itself (composition or "
            "resource resolution) failed before reaching the GUI."
        )

        print(f"[ET-063] sending WM_CLOSE (0x{WM_CLOSE:04x}) to hwnd={hwnd}")
        user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)

        try:
            exit_code = process.wait(timeout=CLEAN_EXIT_TIMEOUT_SECONDS)
            print(f"[ET-063] process exited on its own with exit_code={exit_code}")
        except subprocess.TimeoutExpired:
            pytest.fail(
                f"the frozen executable (pid={process.pid}) did not exit within "
                f"{CLEAN_EXIT_TIMEOUT_SECONDS}s of receiving WM_CLOSE on its own window "
                "handle. This is not treated as a pass by terminating the process -- "
                "cleanup in the finally block below is disclosed as cleanup only, never "
                "as clean-exit evidence."
            )

        assert exit_code == 0, (
            "expected exit code 0 from MainWindow.start()'s normal mainloop()-return "
            f"path (composition.main's EXIT_OK), got {exit_code}"
        )

        lingering = _find_window_by_pid(
            process.pid, WINDOW_TITLE, timeout=WINDOW_GONE_TIMEOUT_SECONDS
        )
        assert lingering is None, (
            f"a window titled {WINDOW_TITLE!r} is still visible for pid={process.pid} "
            "after the process reported exit"
        )
    finally:
        if process.poll() is None:
            # Reached only when the assertions above have already failed (the process did
            # not exit cleanly through WM_CLOSE within the timeout). This terminates a
            # hung process so this test run leaves nothing behind; it is cleanup only and
            # is never substituted for clean-exit evidence.
            process.kill()
            process.wait(timeout=10)
