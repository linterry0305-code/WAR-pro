"""ET-058: the Desktop Shell's startup error boundary, fail-closed (ADR-0012 D9, REQ-12207/12208).

This is the *startup* boundary only. It covers a missing or incomplete packaged ``config/``
set, a Tk root that cannot be created, a window that cannot be built, and a failing
composition root. It is **not** the user-facing validation and error presentation surface --
that is a separately authorized later stage, and nothing here implements or claims it.

Every path is exercised headlessly through ``main()``'s factory seams: no real ``Tk`` root, no
real event loop, no display. The two properties each test defends are the same two ADR-0012 D9
demands: nothing is papered over into an apparent success, and no fallback configuration is
silently substituted for the one that could not be resolved.

ET-072 extends this module's coverage to the *pre-root* branch of the same boundary: a
best-effort, GUI-visible presentation via ``bootstrap_root_factory``/``visible_error_reporter``
for a failure where no root exists yet (``services_factory``/``root_factory`` itself raising),
layered on top of the unconditional ``stderr`` signal this module already covered. Every
pre-existing pre-root-failure test below is extended with an explicit fake
``bootstrap_root_factory`` so it stays headless-safe under the new default -- otherwise the
default combination of a real bootstrap root and the real dialog reporter would show an actual
blocking dialog on a machine with a display, rather than merely failing quietly.
"""

from __future__ import annotations

import inspect
import sys
from pathlib import Path
from typing import Any, Callable

import pytest

from desktop_app.resource_locator import ResourceError
from desktop_app.shell import composition
from desktop_app.shell.main_window import create_root, report_startup_error

ROOT = Path(__file__).resolve().parents[1]


class _FakeRoot:
    def __init__(self) -> None:
        self.mainloop_calls = 0
        self.destroy_calls = 0

        self.withdraw_calls = 0

    def title(self, text: str) -> None:
        return None

    def mainloop(self) -> None:
        self.mainloop_calls += 1

    def destroy(self) -> None:
        self.destroy_calls += 1

    def withdraw(self) -> None:
        self.withdraw_calls += 1


class _FakeWindow:
    def __init__(self, root: Any, services: Any) -> None:
        self.root = root
        self.services = services

    def start(self) -> None:
        self.root.mainloop()


def _root_factory(created: list[_FakeRoot]) -> Callable[[], _FakeRoot]:
    def factory() -> _FakeRoot:
        root = _FakeRoot()
        created.append(root)
        return root

    return factory


def _window_factory(created: list[_FakeWindow]) -> Callable[[Any, Any], _FakeWindow]:
    def factory(root: Any, services: Any) -> _FakeWindow:
        window = _FakeWindow(root, services)
        created.append(window)
        return window

    return factory


def _failing(error: BaseException) -> type:
    """A service double whose construction fails, and whose work methods refuse to run."""

    class _Failing:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            raise error

        def analyze(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("a failed startup must run no analysis")

        def export(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("a failed startup must export nothing")

    return _Failing


def _inert(constructed: list[Any]) -> type:
    class _Inert:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            constructed.append(self)

        def analyze(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("a failed startup must run no analysis")

        def analyze_file(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("a failed startup must run no analysis")

        def export(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("a failed startup must export nothing")

    return _Inert


def _simulate_frozen_without_resources(monkeypatch: pytest.MonkeyPatch, neutral: Path) -> None:
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(neutral / "no_resources" / "app.exe"))
    monkeypatch.delattr(sys, "_MEIPASS", raising=False)


def test_a_failing_composition_root_creates_no_gui_and_returns_failure() -> None:
    roots: list[_FakeRoot] = []
    windows: list[_FakeWindow] = []
    messages: list[str] = []

    def _boom() -> composition.ApplicationServices:
        raise ResourceError("Resource directory not found", path=Path("nowhere") / "config")

    code = composition.main(
        services_factory=_boom,
        root_factory=_root_factory(roots),
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert roots == []
    assert windows == []
    assert len(messages) == 1


def test_analysis_service_construction_failure_builds_no_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _failing(ResourceError("no config")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    roots: list[_FakeRoot] = []
    windows: list[_FakeWindow] = []

    code = composition.main(
        root_factory=_root_factory(roots),
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert windows == []
    assert roots == []


def test_analysis_service_construction_failure_enters_no_event_loop(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _failing(ResourceError("no config")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    roots: list[_FakeRoot] = []

    composition.main(
        root_factory=_root_factory(roots),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=lambda message: None,
    )

    assert all(root.mainloop_calls == 0 for root in roots)


def test_export_service_construction_failure_builds_no_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    constructed: list[Any] = []
    monkeypatch.setattr(composition, "AnalysisService", _inert(constructed))
    monkeypatch.setattr(composition, "ExportService", _failing(OSError("cannot initialise")))
    windows: list[_FakeWindow] = []

    code = composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert windows == []
    assert len(constructed) == 1


def test_window_construction_failure_destroys_the_root_and_returns_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    roots: list[_FakeRoot] = []

    def _boom(root: Any, services: Any) -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("cannot create widget")

    code = composition.main(
        root_factory=_root_factory(roots),
        window_factory=_boom,
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(roots) == 1
    assert roots[0].destroy_calls == 1
    assert roots[0].mainloop_calls == 0


def test_root_factory_failure_returns_failure_and_builds_no_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    windows: list[_FakeWindow] = []

    def _boom() -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("no window station")

    code = composition.main(
        root_factory=_boom,
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert windows == []


def test_a_value_error_from_a_service_constructor_is_a_startup_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The V1 engines raise ``ValueError`` on unusable configuration (ADR-0012 D9)."""

    monkeypatch.setattr(composition, "AnalysisService", _failing(ValueError("bad weights")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    messages: list[str] = []

    code = composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert messages == ["bad weights"]


def test_the_reported_message_is_the_exception_s_own_text(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        composition, "AnalysisService", _failing(ResourceError("Required config file(s) missing"))
    )
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    messages: list[str] = []

    composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=messages.append,
    )

    assert messages == ["Required config file(s) missing"]


def test_a_frozen_runtime_without_resources_fails_closed_with_no_source_tree_fallback(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real services, the real Locator, no packaged resources: no guess is substituted."""

    _simulate_frozen_without_resources(monkeypatch, tmp_path)
    monkeypatch.chdir(tmp_path)
    windows: list[_FakeWindow] = []
    messages: list[str] = []

    code = composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert windows == []
    assert len(messages) == 1
    assert str(ROOT) not in messages[0]
    assert list(tmp_path.iterdir()) == []


def test_a_failed_startup_writes_nothing_to_disk(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _failing(ResourceError("no config")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    monkeypatch.chdir(tmp_path)

    composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory([]),
        error_reporter=lambda message: None,
    )

    assert list(tmp_path.iterdir()) == []


def test_an_unexpected_error_type_is_not_swallowed(monkeypatch: pytest.MonkeyPatch) -> None:
    """No catch-all: only the enumerated startup failures are converted to an exit code."""

    monkeypatch.setattr(composition, "AnalysisService", _failing(RuntimeError("programmer error")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))

    with pytest.raises(RuntimeError):
        composition.main(
            root_factory=_root_factory([]),
            window_factory=_window_factory([]),
            error_reporter=lambda message: None,
        )


def test_an_event_loop_failure_is_not_converted_into_success(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The boundary covers startup only; a failure once running must not read as a clean exit."""

    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))

    class _LoopFails:
        def __init__(self, root: Any, services: Any) -> None:
            self.root = root

        def start(self) -> None:
            raise composition.GUI_STARTUP_ERRORS[0]("event loop died")

    with pytest.raises(composition.GUI_STARTUP_ERRORS[0]):
        composition.main(
            root_factory=_root_factory([]),
            window_factory=_LoopFails,
            error_reporter=lambda message: None,
        )


def test_the_startup_error_reporter_writes_one_readable_line_to_stderr(
    capsys: pytest.CaptureFixture[str],
) -> None:
    report_startup_error("Required config file(s) missing: config")

    captured = capsys.readouterr()

    assert captured.out == ""
    assert captured.err.count("\n") == 1
    assert "Required config file(s) missing: config" in captured.err


def test_startup_failure_exit_code_is_non_zero_and_distinct_from_success() -> None:
    assert composition.EXIT_STARTUP_FAILED != composition.EXIT_OK
    assert composition.EXIT_STARTUP_FAILED != 0


# --- ET-072: pre-root startup failure GUI presentation (RB-12) --------------------------


def test_default_bootstrap_root_factory_is_create_root() -> None:
    signature = inspect.signature(composition.main)
    assert signature.parameters["bootstrap_root_factory"].default is create_root


def test_pre_root_service_failure_attempts_bootstrap_presentation() -> None:
    """A: services_factory() raising is a pre-root failure -- the bootstrap seam fires."""

    bootstrap_roots: list[_FakeRoot] = []
    visible_calls: list[tuple[Any, str]] = []
    messages: list[str] = []

    def _boom() -> composition.ApplicationServices:
        raise ResourceError("Resource directory not found", path=Path("nowhere") / "config")

    code = composition.main(
        services_factory=_boom,
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory(bootstrap_roots),
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(bootstrap_roots) == 1
    assert visible_calls == [(bootstrap_roots[0], messages[0])]
    assert bootstrap_roots[0].withdraw_calls == 1
    assert bootstrap_roots[0].destroy_calls == 1
    assert bootstrap_roots[0].mainloop_calls == 0


def test_root_factory_failure_attempts_bootstrap_presentation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """B: root_factory() raising is also a pre-root failure -- the bootstrap seam fires too."""

    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    bootstrap_roots: list[_FakeRoot] = []
    visible_calls: list[tuple[Any, str]] = []
    messages: list[str] = []

    def _boom() -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("no window station")

    code = composition.main(
        root_factory=_boom,
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory(bootstrap_roots),
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(bootstrap_roots) == 1
    assert visible_calls == [(bootstrap_roots[0], messages[0])]
    assert bootstrap_roots[0].destroy_calls == 1


def test_root_factory_failure_with_failing_bootstrap_falls_back_to_stderr_only(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """B continued: if the bootstrap factory itself also fails, execution falls back safely."""

    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    visible_calls: list[tuple[Any, str]] = []
    messages: list[str] = []

    def _boom() -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("no window station")

    def _bootstrap_boom() -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("no display for a bootstrap root either")

    code = composition.main(
        root_factory=_boom,
        window_factory=_window_factory([]),
        bootstrap_root_factory=_bootstrap_boom,
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert visible_calls == []
    assert len(messages) == 1


def test_a_failing_visible_error_reporter_during_bootstrap_does_not_prevent_the_stderr_signal(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C: the bootstrap root is obtained, but the dialog reporter itself raises."""

    monkeypatch.setattr(composition, "AnalysisService", _failing(ResourceError("no config")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    bootstrap_roots: list[_FakeRoot] = []
    messages: list[str] = []

    def _broken_visible_reporter(root: Any, message: str) -> None:
        raise RuntimeError("dialog failed to render")

    code = composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_root_factory(bootstrap_roots),
        visible_error_reporter=_broken_visible_reporter,
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(bootstrap_roots) == 1
    assert bootstrap_roots[0].destroy_calls == 1
    assert len(messages) == 1


def test_a_failing_bootstrap_root_destroy_does_not_prevent_the_stderr_signal(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Cleanup failure must not suppress stderr or convert failure into success."""

    monkeypatch.setattr(composition, "AnalysisService", _failing(ResourceError("no config")))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    visible_calls: list[tuple[Any, str]] = []
    messages: list[str] = []

    class _UndestroyableRoot:
        def withdraw(self) -> None:
            return None

        def destroy(self) -> None:
            raise RuntimeError("cannot destroy")

    code = composition.main(
        root_factory=_root_factory([]),
        window_factory=_window_factory([]),
        bootstrap_root_factory=_UndestroyableRoot,
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
        error_reporter=messages.append,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(visible_calls) == 1
    assert len(messages) == 1


def test_window_construction_failure_does_not_invoke_bootstrap_root_factory(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """E: the existing-root failure path (ET-059) is unaffected by ET-072."""

    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    roots: list[_FakeRoot] = []
    bootstrap_calls: list[_FakeRoot] = []

    def _boom(root: Any, services: Any) -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("cannot create widget")

    def _bootstrap_factory() -> _FakeRoot:
        bootstrap_root = _FakeRoot()
        bootstrap_calls.append(bootstrap_root)
        return bootstrap_root

    code = composition.main(
        root_factory=_root_factory(roots),
        window_factory=_boom,
        bootstrap_root_factory=_bootstrap_factory,
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(roots) == 1
    assert roots[0].destroy_calls == 1
    assert bootstrap_calls == []


def test_successful_startup_does_not_invoke_bootstrap_root_factory(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """F: the success path (ET-058) is unaffected by ET-072."""

    monkeypatch.setattr(composition, "AnalysisService", _inert([]))
    monkeypatch.setattr(composition, "ExportService", _inert([]))
    roots: list[_FakeRoot] = []
    windows: list[_FakeWindow] = []
    bootstrap_calls: list[_FakeRoot] = []

    def _bootstrap_factory() -> _FakeRoot:
        bootstrap_root = _FakeRoot()
        bootstrap_calls.append(bootstrap_root)
        return bootstrap_root

    code = composition.main(
        root_factory=_root_factory(roots),
        window_factory=_window_factory(windows),
        bootstrap_root_factory=_bootstrap_factory,
        error_reporter=lambda message: None,
    )

    assert code == composition.EXIT_OK
    assert bootstrap_calls == []
    assert roots[0].mainloop_calls == 1
