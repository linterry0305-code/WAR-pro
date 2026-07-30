"""ET-059: Desktop Validation Workflow and Error Presentation.

Scope of this module: ``desktop_app.shell.run_controller`` (source selection, user-triggered
analysis, deterministic UI state, validation/runtime error classification, background-thread
execution) and the ``MainWindow``/``composition`` wiring that connects it to real widgets and
to the startup fatal-error boundary. ET-058's own scope (import inertness, composition,
successful/failed startup) is unchanged and is not re-tested here -- see
``test_desktop_app_shell.py`` and ``test_desktop_app_shell_startup_errors.py``.

Every test here runs **headless**: no real ``Tk`` root, no real event loop, no real file
dialog, no real display. ``RunController`` itself imports no GUI toolkit at all, so most of
this module needs no Tk double whatsoever; the handful of ``MainWindow``-level tests reuse
the same fake-root/fake-widget pattern ET-058's own suite already established.
"""

from __future__ import annotations

import ast
import threading
from pathlib import Path
from typing import Any, Callable

import pytest

from desktop_app.application.analysis_service import (
    AnalysisError,
    AnalysisResult,
    AnalysisStage,
)
from desktop_app.resource_locator import ResourceError
from desktop_app.shell import composition, main_window
from desktop_app.shell.run_controller import RunController, RunState, ViewState

ROOT = Path(__file__).resolve().parents[1]
SHELL_DIR = ROOT / "desktop_app" / "shell"
RUN_CONTROLLER_FILE = SHELL_DIR / "run_controller.py"
MAIN_WINDOW_FILE = SHELL_DIR / "main_window.py"


# --------------------------------------------------------------------------------------
# Headless doubles
# --------------------------------------------------------------------------------------


class _RecordingAnalysisService:
    """Records every ``analyze_file`` call and returns/raises a pre-configured outcome."""

    def __init__(self, outcome: Callable[[Path, Any], AnalysisResult]) -> None:
        self.calls: list[tuple[Path, Any]] = []
        self._outcome = outcome

    def analyze_file(self, raw_records_path: Path, as_of: Any) -> AnalysisResult:
        self.calls.append((raw_records_path, as_of))
        return self._outcome(raw_records_path, as_of)

    def export(self, *args: Any, **kwargs: Any) -> Any:  # pragma: no cover - must never run
        raise AssertionError("RunController must never call export")


def _success(result: AnalysisResult) -> Callable[[Path, Any], AnalysisResult]:
    def outcome(_path: Path, _as_of: Any) -> AnalysisResult:
        return result

    return outcome


def _raising(exc: BaseException) -> Callable[[Path, Any], AnalysisResult]:
    def outcome(_path: Path, _as_of: Any) -> AnalysisResult:
        raise exc

    return outcome


_RESULT = AnalysisResult(
    evidence_set={"e": 1}, decision_brief={"d": 1}, committee_report={"c": 1}, morning_report_markdown="# ok"
)


def _sync_thread_starter(target: Callable[[], None]) -> None:
    """Runs the worker on the calling thread, immediately: no real concurrency, no sleep."""

    target()


def _sync_after_scheduler(callback: Callable[[], None]) -> None:
    """Delivers a background result immediately: proves state transitions deterministically."""

    callback()


class _RecordingAfterScheduler:
    """Captures scheduled callbacks without running them, to prove delivery is deferred."""

    def __init__(self) -> None:
        self.scheduled: list[Callable[[], None]] = []

    def __call__(self, callback: Callable[[], None]) -> None:
        self.scheduled.append(callback)


class _BlockingThreadStarter:
    """Starts a real thread but lets the test control exactly when it may proceed/finish."""

    def __init__(self) -> None:
        self.threads: list[threading.Thread] = []

    def __call__(self, target: Callable[[], None]) -> None:
        thread = threading.Thread(target=target, daemon=True)
        self.threads.append(thread)
        thread.start()


def _view_recorder() -> tuple[list[ViewState], Callable[[ViewState], None]]:
    seen: list[ViewState] = []
    return seen, seen.append


def _controller(
    service: Any,
    *,
    file_dialog: Callable[[], Any] = lambda: None,
    thread_starter: Callable[[Callable[[], None]], None] = _sync_thread_starter,
    after_scheduler: Callable[[Callable[[], None]], None] = _sync_after_scheduler,
) -> tuple[RunController, list[ViewState]]:
    seen, on_state_change = _view_recorder()
    controller = RunController(
        service,
        on_state_change=on_state_change,
        file_dialog=file_dialog,
        after_scheduler=after_scheduler,
        thread_starter=thread_starter,
    )
    return controller, seen


# --------------------------------------------------------------------------------------
# Static-analysis helpers (mirrors test_desktop_app_shell.py's approach, self-contained)
# --------------------------------------------------------------------------------------


def _tree(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _imported_modules(path: Path) -> set[str]:
    modules: set[str] = set()
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
    return modules


def _referenced_identifiers(path: Path) -> set[str]:
    identifiers: set[str] = set()
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Name):
            identifiers.add(node.id)
        elif isinstance(node, ast.Attribute):
            identifiers.add(node.attr)
    return identifiers


def _module_level_calls(path: Path) -> set[str]:
    called: set[str] = set()
    for statement in _tree(path).body:
        if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for node in ast.walk(statement):
            if isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Name):
                    called.add(func.id)
                elif isinstance(func, ast.Attribute):
                    called.add(func.attr)
    return called


# --------------------------------------------------------------------------------------
# 1/6. Import inertness / no-auto-analysis at import
# --------------------------------------------------------------------------------------


def test_run_controller_module_creates_nothing_at_import_time() -> None:
    called = _module_level_calls(RUN_CONTROLLER_FILE)

    assert "Thread" not in called
    assert "Tk" not in called


def test_run_controller_module_imports_no_gui_toolkit() -> None:
    assert not any(module.split(".")[0] == "tkinter" for module in _imported_modules(RUN_CONTROLLER_FILE))


# --------------------------------------------------------------------------------------
# 2/6. Initial state / no-auto-analysis at construction
# --------------------------------------------------------------------------------------


def test_initial_state_is_idle_with_no_source() -> None:
    service = _RecordingAnalysisService(_success(_RESULT))
    controller, seen = _controller(service)

    assert controller.view.state == RunState.IDLE
    assert controller.view.source_path is None
    assert seen == [controller.view]
    assert service.calls == []


def test_construction_calls_no_analysis_service_method() -> None:
    class _Forbidden:
        def analyze_file(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("construction must not run analysis")

        def analyze(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("construction must not run analysis")

    _controller(_Forbidden())  # must not raise


# --------------------------------------------------------------------------------------
# 3/4/17. File-dialog seam: cancel and valid selection
# --------------------------------------------------------------------------------------


def test_cancelled_selection_returns_to_idle_with_no_error() -> None:
    controller, seen = _controller(_RecordingAnalysisService(_success(_RESULT)), file_dialog=lambda: None)

    controller.select_source()

    assert controller.view.state == RunState.IDLE
    assert controller.view.source_path is None
    assert controller.view.error_visible is False
    states = [view.state for view in seen]
    assert states == [RunState.IDLE, RunState.SELECTING, RunState.IDLE]


def test_valid_selection_records_the_chosen_path(tmp_path: Path) -> None:
    chosen = tmp_path / "raw_records.json"
    controller, _ = _controller(_RecordingAnalysisService(_success(_RESULT)), file_dialog=lambda: str(chosen))

    controller.select_source()

    assert controller.view.source_path == chosen
    assert controller.view.state == RunState.IDLE


def test_file_dialog_is_not_invoked_at_construction() -> None:
    calls: list[None] = []

    def dialog() -> None:
        calls.append(None)
        return None

    _controller(_RecordingAnalysisService(_success(_RESULT)), file_dialog=dialog)

    assert calls == []


def test_selecting_while_running_is_a_no_op(tmp_path: Path) -> None:
    """The re-entrancy guard applies to selection too, not only to the run trigger."""

    source = tmp_path / "raw_records.json"
    blocking = _BlockingThreadStarter()
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)),
        file_dialog=lambda: str(source),
        thread_starter=blocking,
        after_scheduler=_RecordingAfterScheduler(),
    )
    controller.select_source()
    controller.run_analysis()
    assert controller.view.state == RunState.RUNNING

    dialog_calls: list[None] = []
    controller._file_dialog = lambda: dialog_calls.append(None) or str(source)  # type: ignore[method-assign]
    controller.select_source()

    assert dialog_calls == []
    assert controller.view.state == RunState.RUNNING


# --------------------------------------------------------------------------------------
# 5/6/16. Single, identity-preserving analysis invocation
# --------------------------------------------------------------------------------------


def test_run_analysis_calls_the_injected_service_exactly_once(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    service = _RecordingAnalysisService(_success(_RESULT))
    controller, _ = _controller(service, file_dialog=lambda: str(source))
    controller.select_source()

    controller.run_analysis()

    assert len(service.calls) == 1
    assert service.calls[0][0] == source


def test_run_analysis_uses_the_exact_injected_instance(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    service_a = _RecordingAnalysisService(_success(_RESULT))
    service_b = _RecordingAnalysisService(_success(_RESULT))
    controller, _ = _controller(service_a, file_dialog=lambda: str(source))
    controller.select_source()

    controller.run_analysis()

    assert service_a.calls != []
    assert service_b.calls == []


def test_run_analysis_without_a_selected_source_is_a_no_op() -> None:
    service = _RecordingAnalysisService(_success(_RESULT))
    controller, _ = _controller(service)

    controller.run_analysis()

    assert service.calls == []
    assert controller.view.state == RunState.IDLE


# --------------------------------------------------------------------------------------
# 8/15. Running state disables controls / repeated-click prevention
# --------------------------------------------------------------------------------------


def test_running_state_disables_select_and_run(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    blocking = _BlockingThreadStarter()
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)),
        file_dialog=lambda: str(source),
        thread_starter=blocking,
        after_scheduler=_RecordingAfterScheduler(),
    )
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.RUNNING
    assert controller.view.select_enabled is False
    assert controller.view.action_enabled is False


def test_repeated_click_while_running_triggers_no_second_call(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    service = _RecordingAnalysisService(_success(_RESULT))
    blocking = _BlockingThreadStarter()
    controller, _ = _controller(
        service, file_dialog=lambda: str(source), thread_starter=blocking, after_scheduler=_RecordingAfterScheduler()
    )
    controller.select_source()
    controller.run_analysis()

    controller.run_analysis()
    controller.run_analysis()

    assert len(blocking.threads) == 1


# --------------------------------------------------------------------------------------
# 9/14. Success state / stale-error clearing
# --------------------------------------------------------------------------------------


def test_successful_run_reaches_success_state_with_the_result(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    controller, _ = _controller(_RecordingAnalysisService(_success(_RESULT)), file_dialog=lambda: str(source))
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.SUCCESS
    assert controller.view.result is _RESULT
    assert controller.view.error_visible is False
    assert controller.view.error_message is None


def test_stale_error_is_cleared_after_a_later_success(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    outcomes = iter([_raising(ValueError("bad json")), _success(_RESULT)])

    class _Flaky(_RecordingAnalysisService):
        def analyze_file(self, raw_records_path: Path, as_of: Any) -> AnalysisResult:
            self.calls.append((raw_records_path, as_of))
            return next(outcomes)(raw_records_path, as_of)

    controller, _ = _controller(_Flaky(_success(_RESULT)), file_dialog=lambda: str(source))
    controller.select_source()
    controller.run_analysis()
    assert controller.view.state == RunState.VALIDATION_ERROR

    controller.run_analysis()

    assert controller.view.state == RunState.SUCCESS
    assert controller.view.error_message is None
    assert controller.view.error_visible is False


# --------------------------------------------------------------------------------------
# 10/11/12/13. Error classification and retry
# --------------------------------------------------------------------------------------


def test_a_value_error_is_a_validation_error(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    controller, _ = _controller(
        _RecordingAnalysisService(_raising(ValueError("malformed raw records"))),
        file_dialog=lambda: str(source),
    )
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.VALIDATION_ERROR
    assert controller.view.error_message == "malformed raw records"
    assert controller.view.error_visible is True


def test_an_os_error_is_a_validation_error(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    controller, _ = _controller(
        _RecordingAnalysisService(_raising(OSError("cannot read file"))), file_dialog=lambda: str(source)
    )
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.VALIDATION_ERROR


def test_an_analysis_error_is_a_runtime_error(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    stage_error = AnalysisError(AnalysisStage.DECISION, "decision stage failed: bad weights")
    controller, _ = _controller(_RecordingAnalysisService(_raising(stage_error)), file_dialog=lambda: str(source))
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.RUNTIME_ERROR
    assert "bad weights" in (controller.view.error_message or "")


def test_an_unexpected_exception_is_not_swallowed(tmp_path: Path) -> None:
    """No catch-all: only AnalysisError/ValueError/OSError become a UI error state."""

    source = tmp_path / "raw_records.json"
    controller, _ = _controller(
        _RecordingAnalysisService(_raising(RuntimeError("programmer error"))), file_dialog=lambda: str(source)
    )
    controller.select_source()

    with pytest.raises(RuntimeError):
        controller.run_analysis()

    assert controller.view.state == RunState.RUNNING  # never reports a false success


def test_retry_after_a_validation_error_can_succeed(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    outcomes = iter([_raising(ValueError("bad json")), _success(_RESULT)])

    class _Flaky(_RecordingAnalysisService):
        def analyze_file(self, raw_records_path: Path, as_of: Any) -> AnalysisResult:
            self.calls.append((raw_records_path, as_of))
            return next(outcomes)(raw_records_path, as_of)

    controller, _ = _controller(_Flaky(_success(_RESULT)), file_dialog=lambda: str(source))
    controller.select_source()
    controller.run_analysis()
    assert controller.view.action_enabled is True  # error state allows retry

    controller.run_analysis()

    assert controller.view.state == RunState.SUCCESS


def test_after_an_error_select_and_run_are_re_enabled(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    controller, _ = _controller(
        _RecordingAnalysisService(_raising(ValueError("bad json"))), file_dialog=lambda: str(source)
    )
    controller.select_source()
    controller.run_analysis()

    assert controller.view.select_enabled is True
    assert controller.view.action_enabled is True


# --------------------------------------------------------------------------------------
# 20. No filesystem writes / 7. no-auto-export
# --------------------------------------------------------------------------------------


def test_a_run_writes_nothing_to_disk(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    source = tmp_path / "raw_records.json"
    controller, _ = _controller(_RecordingAnalysisService(_success(_RESULT)), file_dialog=lambda: str(source))
    controller.select_source()

    controller.run_analysis()

    assert list(tmp_path.iterdir()) == []


def test_run_controller_never_references_export_service() -> None:
    assert "ExportService" not in _referenced_identifiers(RUN_CONTROLLER_FILE)
    assert "export" not in _imported_modules(RUN_CONTROLLER_FILE)


# --------------------------------------------------------------------------------------
# 19. No preview
# --------------------------------------------------------------------------------------


def test_main_window_never_reads_into_the_analysis_result_content() -> None:
    identifiers = _referenced_identifiers(MAIN_WINDOW_FILE)

    for forbidden in ("morning_report_markdown", "evidence_set", "decision_brief", "committee_report"):
        assert forbidden not in identifiers


# --------------------------------------------------------------------------------------
# 23/24. Main-thread delivery contract / REQ-12221 background-execution evidence
# --------------------------------------------------------------------------------------


def test_result_delivery_goes_through_the_after_scheduler_not_directly(tmp_path: Path) -> None:
    source = tmp_path / "raw_records.json"
    recorder = _RecordingAfterScheduler()
    controller, seen = _controller(
        _RecordingAnalysisService(_success(_RESULT)),
        file_dialog=lambda: str(source),
        thread_starter=_sync_thread_starter,
        after_scheduler=recorder,
    )
    controller.select_source()

    controller.run_analysis()

    # The worker ran synchronously (sync thread starter) but delivery was captured, not
    # applied: state is still RUNNING until the recorded callback is invoked by the caller.
    assert controller.view.state == RunState.RUNNING
    assert len(recorder.scheduled) == 1

    recorder.scheduled[0]()

    assert controller.view.state == RunState.SUCCESS


def test_default_execution_uses_a_real_background_thread_and_does_not_block(tmp_path: Path) -> None:
    """REQ-12221 evidence: the calling thread is never blocked for the run's duration."""

    source = tmp_path / "raw_records.json"
    entered = threading.Event()
    release = threading.Event()

    class _Slow:
        def analyze_file(self, raw_records_path: Path, as_of: Any) -> AnalysisResult:
            entered.set()
            assert release.wait(timeout=2), "test setup error: release was never signalled"
            return _RESULT

    delivered: list[ViewState] = []
    controller = RunController(
        _Slow(),
        on_state_change=delivered.append,
        file_dialog=lambda: str(source),
        after_scheduler=lambda callback: callback(),
        # thread_starter intentionally omitted: exercises the real production default.
    )
    controller.select_source()

    controller.run_analysis()  # must return immediately; the real work is on a worker thread

    assert entered.wait(timeout=2), "the worker thread never started"
    assert controller.view.state == RunState.RUNNING  # main thread was not blocked waiting

    release.set()
    for _ in range(200):
        if controller.view.state == RunState.SUCCESS:
            break
        threading.Event().wait(0.01)
    assert controller.view.state == RunState.SUCCESS


# --------------------------------------------------------------------------------------
# MainWindow / composition wiring
# --------------------------------------------------------------------------------------


class _FakeRoot:
    def __init__(self) -> None:
        self.titles: list[str] = []
        self.after_calls: list[Callable[[], None]] = []
        self.destroy_calls = 0

    def title(self, text: str) -> None:
        self.titles.append(text)

    def after(self, _delay: int, callback: Callable[[], None]) -> None:
        self.after_calls.append(callback)

    def destroy(self) -> None:
        self.destroy_calls += 1


class _FakeContent:
    def __init__(self) -> None:
        self.select_button = _FakeButton()
        self.run_button = _FakeButton()
        self.updates: list[ViewState] = []

    def update(self, view: ViewState) -> None:
        self.updates.append(view)


class _FakeButton:
    def __init__(self) -> None:
        self.command: Callable[[], None] | None = None

    def configure(self, *, command: Callable[[], None] | None = None, **_kwargs: Any) -> None:
        if command is not None:
            self.command = command


def test_main_window_wires_the_select_and_run_buttons_to_the_controller() -> None:
    root = _FakeRoot()
    content = _FakeContent()
    services = composition.ApplicationServices(
        analysis=_RecordingAnalysisService(_success(_RESULT)), export=None
    )

    window = main_window.MainWindow(
        root, services, content_builder=lambda _root: content, file_dialog=lambda: None
    )

    assert content.select_button.command == window.controller.select_source
    assert content.run_button.command == window.controller.run_analysis


def test_main_window_renders_the_initial_state_into_the_content() -> None:
    root = _FakeRoot()
    content = _FakeContent()
    services = composition.ApplicationServices(
        analysis=_RecordingAnalysisService(_success(_RESULT)), export=None
    )

    main_window.MainWindow(root, services, content_builder=lambda _root: content, file_dialog=lambda: None)

    assert len(content.updates) == 1
    assert content.updates[0].state == RunState.IDLE


def test_main_window_construction_calls_no_analysis_service_method() -> None:
    class _Forbidden:
        def analyze_file(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("construction must not run analysis")

        def export(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("construction must not export")

    root = _FakeRoot()
    services = composition.ApplicationServices(analysis=_Forbidden(), export=None)

    main_window.MainWindow(root, services, content_builder=lambda _root: None, file_dialog=lambda: None)


def test_main_window_default_after_scheduler_uses_root_after() -> None:
    root = _FakeRoot()
    content = _FakeContent()
    service = _RecordingAnalysisService(_success(_RESULT))
    services = composition.ApplicationServices(analysis=service, export=None)
    window = main_window.MainWindow(
        root,
        services,
        content_builder=lambda _root: content,
        file_dialog=lambda: "raw_records.json",
        thread_starter=_sync_thread_starter,
    )

    window.controller.select_source()
    window.controller.run_analysis()

    assert len(root.after_calls) == 1
    assert window.controller.view.state == RunState.RUNNING
    root.after_calls[0]()
    assert window.controller.view.state == RunState.SUCCESS


# --------------------------------------------------------------------------------------
# Startup fatal-error visibility (composition.py, root-exists-only policy)
# --------------------------------------------------------------------------------------


def test_visible_error_reporter_is_not_called_before_a_root_exists() -> None:
    visible_calls: list[tuple[Any, str]] = []

    def _boom() -> composition.ApplicationServices:
        raise ResourceError("no config", path=Path("nowhere"))

    code = composition.main(
        services_factory=_boom,
        root_factory=lambda: (_ for _ in ()).throw(AssertionError("root_factory must not run")),
        window_factory=lambda root, services: (_ for _ in ()).throw(AssertionError("unreachable")),
        error_reporter=lambda message: None,
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert visible_calls == []


def test_visible_error_reporter_is_called_once_when_the_root_already_exists() -> None:
    roots: list[_FakeRoot] = []
    visible_calls: list[tuple[Any, str]] = []

    def _root_factory() -> _FakeRoot:
        root = _FakeRoot()
        roots.append(root)
        return root

    def _window_factory(root: Any, services: Any) -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("cannot create widget")

    code = composition.main(
        root_factory=_root_factory,
        window_factory=_window_factory,
        error_reporter=lambda message: None,
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(visible_calls) == 1
    assert visible_calls[0][0] is roots[0]
    assert "cannot create widget" in visible_calls[0][1]


def test_a_failing_visible_error_reporter_does_not_prevent_the_stderr_signal() -> None:
    roots: list[_FakeRoot] = []
    stderr_messages: list[str] = []

    def _root_factory() -> _FakeRoot:
        root = _FakeRoot()
        roots.append(root)
        return root

    def _window_factory(root: Any, services: Any) -> Any:
        raise composition.GUI_STARTUP_ERRORS[0]("cannot create widget")

    def _broken_visible_reporter(root: Any, message: str) -> None:
        raise RuntimeError("no display available")

    code = composition.main(
        root_factory=_root_factory,
        window_factory=_window_factory,
        error_reporter=stderr_messages.append,
        visible_error_reporter=_broken_visible_reporter,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert stderr_messages == ["cannot create widget"]


def test_default_visible_error_reporter_is_show_error_dialog() -> None:
    import inspect

    signature = inspect.signature(composition.main)
    assert signature.parameters["visible_error_reporter"].default is main_window.show_error_dialog
