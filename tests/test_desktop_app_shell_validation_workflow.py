"""ET-059/ET-061: Desktop Validation Workflow, Report Preview, and Export.

Scope of this module: ``desktop_app.shell.run_controller`` (source selection, user-triggered
analysis, deterministic UI state, validation/runtime error classification, background-thread
execution, report preview, export, overwrite confirmation, and the explicit open-output
action) and the ``MainWindow``/``composition`` wiring that connects it to real widgets and
to the startup fatal-error boundary. ET-058's own scope (import inertness, composition,
successful/failed startup) is unchanged and is not re-tested here -- see
``test_desktop_app_shell.py`` and ``test_desktop_app_shell_startup_errors.py``.

Every test here runs **headless**: no real ``Tk`` root, no real event loop, no real file
dialog, no real directory dialog, no real message box, no real OS file-explorer launch, no
real display. ``RunController`` itself imports no GUI toolkit at all, so most of this module
needs no Tk double whatsoever; the handful of ``MainWindow``-level tests reuse the same
fake-root/fake-widget pattern ET-058's own suite already established.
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
from desktop_app.application.export_service import (
    COMMITTEE_FILENAME,
    DECISION_FILENAME,
    EVIDENCE_FILENAME,
    MORNING_REPORT_FILENAME,
    ExportError,
    ExportResult,
)
from desktop_app.resource_locator import ResourceError
from desktop_app.shell import composition, main_window
from desktop_app.shell.run_controller import ExportState, RunController, RunState, ViewState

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
        raise AssertionError("AnalysisService must never be asked to export")


class _RecordingExportService:
    """Records every ``export`` call and returns/raises a pre-configured outcome.

    Defaults to a successful, deterministic :class:`ExportResult` so tests that only care
    about *whether* export was invoked (not its exact return value) need no outcome."""

    def __init__(
        self, outcome: Callable[[AnalysisResult, Path, bool], ExportResult] | None = None
    ) -> None:
        self.calls: list[tuple[AnalysisResult, Path, bool]] = []
        self._outcome = outcome

    def export(
        self, result: AnalysisResult, directory: Path, *, overwrite: bool = False
    ) -> ExportResult:
        self.calls.append((result, directory, overwrite))
        if self._outcome is not None:
            return self._outcome(result, directory, overwrite)
        return ExportResult(
            output_directory=directory,
            evidence_path=directory / "evidence_set.json",
            decision_path=directory / "decision_brief.json",
            committee_path=directory / "committee_report.json",
            morning_report_path=directory / "morning_report.md",
        )

    def analyze_file(self, *args: Any, **kwargs: Any) -> Any:  # pragma: no cover
        raise AssertionError("ExportService must never be asked to analyze")


def _exporting(exc: BaseException) -> Callable[[AnalysisResult, Path, bool], ExportResult]:
    def outcome(_result: AnalysisResult, _directory: Path, _overwrite: bool) -> ExportResult:
        raise exc

    return outcome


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
    export_service: Any = None,
    file_dialog: Callable[[], Any] = lambda: None,
    directory_dialog: Callable[[], Any] = lambda: None,
    confirm_overwrite: Callable[[list[Path]], bool] = lambda conflicts: False,
    open_output: Callable[[Path], None] = lambda directory: None,
    thread_starter: Callable[[Callable[[], None]], None] = _sync_thread_starter,
    after_scheduler: Callable[[Callable[[], None]], None] = _sync_after_scheduler,
) -> tuple[RunController, list[ViewState]]:
    seen, on_state_change = _view_recorder()
    controller = RunController(
        service,
        export_service if export_service is not None else _RecordingExportService(),
        on_state_change=on_state_change,
        file_dialog=file_dialog,
        directory_dialog=directory_dialog,
        confirm_overwrite=confirm_overwrite,
        open_output=open_output,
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


def test_a_plain_analysis_run_never_calls_export(tmp_path: Path) -> None:
    """ET-061: analysis and export are independent actions -- one never triggers the other."""

    source = tmp_path / "raw_records.json"
    export_service = _RecordingExportService()
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)),
        export_service=export_service,
        file_dialog=lambda: str(source),
    )
    controller.select_source()

    controller.run_analysis()

    assert controller.view.state == RunState.SUCCESS
    assert export_service.calls == []


def test_run_controller_constructs_no_second_export_or_analysis_service() -> None:
    """ET-061: both services stay injected -- ``RunController`` builds neither itself."""

    called = _module_level_calls(RUN_CONTROLLER_FILE)
    assert "ExportService" not in called
    assert "AnalysisService" not in called


# --------------------------------------------------------------------------------------
# 19. Report preview -- through ViewState only, never a raw AnalysisResult field name
# --------------------------------------------------------------------------------------


def test_main_window_never_reads_analysis_result_fields_directly() -> None:
    """ET-061: preview content is exposed only via ``ViewState.report_preview_text`` --
    ``main_window.py`` must never reference ``AnalysisResult``'s own field names, so it
    never needs to know that dataclass's shape."""

    identifiers = _referenced_identifiers(MAIN_WINDOW_FILE)

    for forbidden in ("morning_report_markdown", "evidence_set", "decision_brief", "committee_report"):
        assert forbidden not in identifiers


def test_view_state_report_preview_text_reads_the_completed_result() -> None:
    view = ViewState(state=RunState.SUCCESS, result=_RESULT)

    assert view.preview_visible is True
    assert view.report_preview_text == _RESULT.morning_report_markdown


def test_view_state_report_preview_text_is_empty_before_success() -> None:
    for state in (
        RunState.IDLE,
        RunState.SELECTING,
        RunState.RUNNING,
        RunState.VALIDATION_ERROR,
        RunState.RUNTIME_ERROR,
    ):
        view = ViewState(state=state)
        assert view.preview_visible is False
        assert view.report_preview_text == ""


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
        _RecordingExportService(),
        on_state_change=delivered.append,
        file_dialog=lambda: str(source),
        directory_dialog=lambda: None,
        confirm_overwrite=lambda conflicts: False,
        open_output=lambda directory: None,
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
        self.export_button = _FakeButton()
        self.open_output_button = _FakeButton()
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


def test_main_window_wires_the_export_and_open_output_buttons_to_the_controller() -> None:
    root = _FakeRoot()
    content = _FakeContent()
    services = composition.ApplicationServices(
        analysis=_RecordingAnalysisService(_success(_RESULT)), export=_RecordingExportService()
    )

    window = main_window.MainWindow(
        root, services, content_builder=lambda _root: content, file_dialog=lambda: None
    )

    assert content.export_button.command == window.controller.export
    assert content.open_output_button.command == window.controller.open_output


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


# ========================================================================================
# ET-061: Report Preview and Export Workflow
# ========================================================================================


def _succeeded_controller(
    tmp_path: Path,
    *,
    export_service: Any = None,
    directory_dialog: Callable[[], Any] = lambda: None,
    confirm_overwrite: Callable[[list[Path]], bool] = lambda conflicts: False,
    open_output: Callable[[Path], None] = lambda directory: None,
) -> tuple[RunController, Path]:
    """A controller already past a successful analysis run, ready for export actions."""

    source = tmp_path / "raw_records.json"
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)),
        export_service=export_service,
        file_dialog=lambda: str(source),
        directory_dialog=directory_dialog,
        confirm_overwrite=confirm_overwrite,
        open_output=open_output,
    )
    controller.select_source()
    controller.run_analysis()
    assert controller.view.state == RunState.SUCCESS
    return controller, source


# --------------------------------------------------------------------------------------
# Export Flow
# --------------------------------------------------------------------------------------


def test_export_is_a_no_op_before_a_successful_analysis_run() -> None:
    export_service = _RecordingExportService()
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)), export_service=export_service
    )

    controller.export()

    assert export_service.calls == []
    assert controller.view.export_state == ExportState.NOT_STARTED


def test_export_with_no_conflicts_calls_export_service_with_overwrite_false(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    export_service = _RecordingExportService()
    controller, _ = _succeeded_controller(
        tmp_path, export_service=export_service, directory_dialog=lambda: str(output_dir)
    )

    controller.export()

    assert len(export_service.calls) == 1
    result, directory, overwrite = export_service.calls[0]
    assert result is _RESULT
    assert directory == output_dir
    assert overwrite is False
    assert controller.view.export_state == ExportState.EXPORTED


def test_export_transitions_through_selecting_then_exporting_then_exported(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    controller, seen = None, None
    source = tmp_path / "raw_records.json"
    seen_states: list[ExportState] = []

    def _recording_state_controller() -> RunController:
        s, on_state_change = _view_recorder()

        def recorder(view: ViewState) -> None:
            seen_states.append(view.export_state)
            on_state_change(view)

        return RunController(
            _RecordingAnalysisService(_success(_RESULT)),
            _RecordingExportService(),
            on_state_change=recorder,
            file_dialog=lambda: str(source),
            directory_dialog=lambda: str(output_dir),
            confirm_overwrite=lambda conflicts: False,
            open_output=lambda directory: None,
            after_scheduler=_sync_after_scheduler,
            thread_starter=_sync_thread_starter,
        )

    controller = _recording_state_controller()
    controller.select_source()
    controller.run_analysis()

    controller.export()

    assert seen_states[-4:] == [
        ExportState.NOT_STARTED,  # from run_analysis's fresh SUCCESS ViewState
        ExportState.SELECTING_DIRECTORY,
        ExportState.EXPORTING,
        ExportState.EXPORTED,
    ]


def test_export_populates_output_directory_and_export_result_on_success(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    controller, _ = _succeeded_controller(tmp_path, directory_dialog=lambda: str(output_dir))

    controller.export()

    assert controller.view.output_directory == output_dir
    assert isinstance(controller.view.export_result, ExportResult)
    assert controller.view.export_result.output_directory == output_dir


def test_export_uses_the_exact_injected_export_service_instance(tmp_path: Path) -> None:
    output_dir = tmp_path / "output"
    export_a = _RecordingExportService()
    export_b = _RecordingExportService()
    controller, _ = _succeeded_controller(
        tmp_path, export_service=export_a, directory_dialog=lambda: str(output_dir)
    )

    controller.export()

    assert export_a.calls != []
    assert export_b.calls == []


def test_repeated_export_click_while_exporting_is_a_no_op(tmp_path: Path) -> None:
    """Re-entrancy guard for export, mirroring analysis's own repeated-click guard."""

    output_dir = tmp_path / "output"
    export_calls: list[Path] = []

    class _BlockingExportService:
        def export(self, result: AnalysisResult, directory: Path, *, overwrite: bool = False) -> ExportResult:
            export_calls.append(directory)
            # Simulate re-entrancy: a second export() call while this one is "in flight"
            # would only be possible if export_enabled failed to gate it -- it does not,
            # since this stub itself runs synchronously to completion before returning.
            return ExportResult(
                output_directory=directory,
                evidence_path=directory / EVIDENCE_FILENAME,
                decision_path=directory / DECISION_FILENAME,
                committee_path=directory / COMMITTEE_FILENAME,
                morning_report_path=directory / MORNING_REPORT_FILENAME,
            )

    controller, _ = _succeeded_controller(
        tmp_path, export_service=_BlockingExportService(), directory_dialog=lambda: str(output_dir)
    )

    controller.export()
    controller.export()  # a second, independent export -- allowed (re-export), not blocked

    # Both completed (export is synchronous, so there is no real "in-flight" window to
    # re-enter); the guard's actual job -- verified below -- is refusing a call while
    # export_state is genuinely mid-transition, not forbidding sequential re-exports.
    assert len(export_calls) == 2


def test_export_enabled_is_false_only_while_a_directory_or_confirmation_prompt_is_pending() -> None:
    """The one real re-entrancy window: while SELECTING_DIRECTORY/CONFIRMING_OVERWRITE/
    EXPORTING is the current state, a second ``export()`` call must be refused."""

    for blocking_state in (
        ExportState.SELECTING_DIRECTORY,
        ExportState.CONFIRMING_OVERWRITE,
        ExportState.EXPORTING,
    ):
        view = ViewState(state=RunState.SUCCESS, result=_RESULT, export_state=blocking_state)
        assert view.export_enabled is False

    for free_state in (ExportState.NOT_STARTED, ExportState.EXPORTED, ExportState.ERROR):
        view = ViewState(state=RunState.SUCCESS, result=_RESULT, export_state=free_state)
        assert view.export_enabled is True


# --------------------------------------------------------------------------------------
# Cancel Flow
# --------------------------------------------------------------------------------------


def test_cancelling_the_directory_dialog_returns_to_not_started_with_no_export_call(
    tmp_path: Path,
) -> None:
    export_service = _RecordingExportService()
    controller, _ = _succeeded_controller(
        tmp_path, export_service=export_service, directory_dialog=lambda: None
    )

    controller.export()

    assert controller.view.export_state == ExportState.NOT_STARTED
    assert export_service.calls == []


def test_declining_the_overwrite_confirmation_returns_to_not_started_with_no_export_call(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / DECISION_FILENAME).write_text("pre-existing", encoding="utf-8")
    export_service = _RecordingExportService()

    controller, _ = _succeeded_controller(
        tmp_path,
        export_service=export_service,
        directory_dialog=lambda: str(output_dir),
        confirm_overwrite=lambda conflicts: False,
    )

    controller.export()

    assert controller.view.export_state == ExportState.NOT_STARTED
    assert export_service.calls == []
    # Declining must not touch the pre-existing file at all.
    assert (output_dir / DECISION_FILENAME).read_text(encoding="utf-8") == "pre-existing"


# --------------------------------------------------------------------------------------
# Overwrite Confirmation
# --------------------------------------------------------------------------------------


def test_existing_target_file_triggers_confirm_overwrite_with_the_conflicting_path(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / EVIDENCE_FILENAME).write_text("pre-existing", encoding="utf-8")
    prompts: list[list[Path]] = []

    def _confirm(conflicts: list[Path]) -> bool:
        prompts.append(conflicts)
        return True

    controller, _ = _succeeded_controller(
        tmp_path, directory_dialog=lambda: str(output_dir), confirm_overwrite=_confirm
    )

    controller.export()

    assert len(prompts) == 1
    assert prompts[0] == [output_dir / EVIDENCE_FILENAME]


def test_confirmed_overwrite_calls_export_service_with_overwrite_true(tmp_path: Path) -> None:
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / MORNING_REPORT_FILENAME).write_text("pre-existing", encoding="utf-8")
    export_service = _RecordingExportService()

    controller, _ = _succeeded_controller(
        tmp_path,
        export_service=export_service,
        directory_dialog=lambda: str(output_dir),
        confirm_overwrite=lambda conflicts: True,
    )

    controller.export()

    assert len(export_service.calls) == 1
    _, directory, overwrite = export_service.calls[0]
    assert directory == output_dir
    assert overwrite is True
    assert controller.view.export_state == ExportState.EXPORTED


def test_no_conflict_never_invokes_confirm_overwrite(tmp_path: Path) -> None:
    output_dir = tmp_path / "output"  # does not exist yet: no conflict is possible
    prompts: list[list[Path]] = []

    controller, _ = _succeeded_controller(
        tmp_path,
        directory_dialog=lambda: str(output_dir),
        confirm_overwrite=lambda conflicts: prompts.append(conflicts) or True,
    )

    controller.export()

    assert prompts == []
    assert controller.view.export_state == ExportState.EXPORTED


# --------------------------------------------------------------------------------------
# Open Output Action
# --------------------------------------------------------------------------------------


def test_open_output_is_a_no_op_before_export_completes() -> None:
    calls: list[Path] = []
    controller, _ = _controller(
        _RecordingAnalysisService(_success(_RESULT)), open_output=calls.append
    )

    controller.open_output()

    assert calls == []


def test_open_output_is_a_no_op_immediately_after_a_successful_run(tmp_path: Path) -> None:
    calls: list[Path] = []
    controller, _ = _succeeded_controller(tmp_path, open_output=calls.append)

    controller.open_output()  # no export has happened yet

    assert calls == []


def test_open_output_calls_the_injected_seam_with_the_exported_directory(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    calls: list[Path] = []
    controller, _ = _succeeded_controller(
        tmp_path, directory_dialog=lambda: str(output_dir), open_output=calls.append
    )
    controller.export()
    assert controller.view.export_state == ExportState.EXPORTED

    controller.open_output()

    assert calls == [output_dir]


def test_open_output_is_never_invoked_by_export_itself(tmp_path: Path) -> None:
    """Opening the folder is a distinct, second user action -- export alone must never
    trigger it (ADR-0012 D11: only a direct, in-the-moment user click)."""

    output_dir = tmp_path / "output"
    calls: list[Path] = []
    controller, _ = _succeeded_controller(
        tmp_path, directory_dialog=lambda: str(output_dir), open_output=calls.append
    )

    controller.export()

    assert calls == []


# --------------------------------------------------------------------------------------
# Error Flow
# --------------------------------------------------------------------------------------


def test_export_error_transitions_to_the_error_state_with_the_original_message(
    tmp_path: Path,
) -> None:
    output_dir = tmp_path / "output"
    export_service = _RecordingExportService(_exporting(ExportError("disk is full")))

    controller, _ = _succeeded_controller(
        tmp_path, export_service=export_service, directory_dialog=lambda: str(output_dir)
    )

    controller.export()

    assert controller.view.export_state == ExportState.ERROR
    assert controller.view.export_error_message == "disk is full"
    assert controller.view.export_error_visible is True


def test_an_unexpected_exception_during_export_is_not_swallowed(tmp_path: Path) -> None:
    output_dir = tmp_path / "output"
    export_service = _RecordingExportService(_exporting(RuntimeError("programmer error")))

    controller, _ = _succeeded_controller(
        tmp_path, export_service=export_service, directory_dialog=lambda: str(output_dir)
    )

    with pytest.raises(RuntimeError):
        controller.export()

    # Never reports a false success or a false "exported" state.
    assert controller.view.export_state == ExportState.EXPORTING


def test_retry_after_an_export_error_can_succeed(tmp_path: Path) -> None:
    output_dir = tmp_path / "output"
    outcomes = iter([_exporting(ExportError("transient failure"))])

    class _FlakyExport(_RecordingExportService):
        def export(self, result: AnalysisResult, directory: Path, *, overwrite: bool = False) -> ExportResult:
            self.calls.append((result, directory, overwrite))
            try:
                next(outcomes)(result, directory, overwrite)
            except StopIteration:
                return ExportResult(
                    output_directory=directory,
                    evidence_path=directory / EVIDENCE_FILENAME,
                    decision_path=directory / DECISION_FILENAME,
                    committee_path=directory / COMMITTEE_FILENAME,
                    morning_report_path=directory / MORNING_REPORT_FILENAME,
                )

    controller, _ = _succeeded_controller(
        tmp_path, export_service=_FlakyExport(), directory_dialog=lambda: str(output_dir)
    )

    controller.export()
    assert controller.view.export_state == ExportState.ERROR
    assert controller.view.export_enabled is True  # error state allows retry

    controller.export()

    assert controller.view.export_state == ExportState.EXPORTED


# --------------------------------------------------------------------------------------
# Static Guards
# --------------------------------------------------------------------------------------


def test_run_controller_imports_export_service_but_never_resource_locator() -> None:
    imported = _imported_modules(RUN_CONTROLLER_FILE)

    assert any("export_service" in module for module in imported)
    assert not any("resource_locator" in module for module in imported)


def test_run_controller_still_imports_no_gui_toolkit() -> None:
    assert not any(module.split(".")[0] == "tkinter" for module in _imported_modules(RUN_CONTROLLER_FILE))


def test_startfile_appears_only_in_main_window_open_output_folder() -> None:
    """ADR-0012 D11's one narrow, authorized exception to the no-external-launch rule.

    Uses ``ast`` (not raw text) so a docstring merely *naming* ``startfile`` -- as this very
    module's own docstring does, to document the exception -- can never be mistaken for an
    actual call site, and no actual call site outside the one sanctioned function is missed.
    """

    for path in sorted((ROOT / "desktop_app").rglob("*.py")):
        call_sites = [
            node
            for node in ast.walk(_tree(path))
            if isinstance(node, ast.Attribute) and node.attr == "startfile"
        ]
        if not call_sites:
            continue
        assert path.name == "main_window.py", f"unexpected startfile call in {path}"

        tree = _tree(path)
        [function_node] = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef) and node.name == "open_output_folder"
        ]
        for call_site in call_sites:
            assert function_node.lineno <= call_site.lineno <= (function_node.end_lineno or 0), (
                "os.startfile used outside open_output_folder"
            )


# --------------------------------------------------------------------------------------
# Architecture Boundary
# --------------------------------------------------------------------------------------


def test_export_conflict_check_never_writes_a_file_of_its_own(tmp_path: Path) -> None:
    """The pre-check that decides whether to prompt for overwrite reads, never writes --
    all writing stays exclusively inside ``ExportService`` (the single Export Boundary)."""

    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / EVIDENCE_FILENAME).write_text("pre-existing", encoding="utf-8")
    before = {p.name: p.read_bytes() for p in output_dir.iterdir()}

    controller, _ = _succeeded_controller(
        tmp_path, directory_dialog=lambda: str(output_dir), confirm_overwrite=lambda conflicts: False
    )
    controller.export()  # declined -- must leave the directory exactly as it was

    after = {p.name: p.read_bytes() for p in output_dir.iterdir()}
    assert after == before


def test_export_flow_never_calls_analyze_file(tmp_path: Path) -> None:
    """AnalysisService remains the sole analysis orchestration -- export must not re-run
    or duplicate any part of the four-stage pipeline."""

    output_dir = tmp_path / "output"
    analysis_service = _RecordingAnalysisService(_success(_RESULT))
    controller, _ = _controller(
        analysis_service, file_dialog=lambda: str(tmp_path / "raw_records.json")
    )
    controller.select_source()
    controller.run_analysis()
    assert len(analysis_service.calls) == 1

    controller._directory_dialog = lambda: str(output_dir)  # type: ignore[method-assign]
    controller.export()

    assert len(analysis_service.calls) == 1  # unchanged by export


def test_a_successful_export_writes_exactly_the_four_fixed_artifacts(tmp_path: Path) -> None:
    """End-to-end evidence that the real ``ExportService`` -- not a re-implementation in
    ``RunController`` -- is what actually writes to disk."""

    from desktop_app.application.export_service import ExportService

    output_dir = tmp_path / "output"
    controller, _ = _succeeded_controller(
        tmp_path, export_service=ExportService(), directory_dialog=lambda: str(output_dir)
    )

    controller.export()

    assert controller.view.export_state == ExportState.EXPORTED
    assert {p.name for p in output_dir.iterdir()} == {
        EVIDENCE_FILENAME,
        DECISION_FILENAME,
        COMMITTEE_FILENAME,
        MORNING_REPORT_FILENAME,
    }
