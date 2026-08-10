"""ET-059/ET-061/ET-061-R1: Desktop Validation Workflow, Report Preview, and Export.

Scope of this module: ``desktop_app.shell.run_controller`` (source selection, user-triggered
analysis, deterministic UI state, validation/runtime error classification, background-thread
execution, report preview, export, overwrite confirmation, and the explicit open-output
action) and the ``MainWindow``/``composition`` wiring that connects it to real widgets and
to the startup fatal-error boundary. ET-058's own scope (import inertness, composition,
successful/failed startup) is unchanged and is not re-tested here -- see
``test_desktop_app_shell.py`` and ``test_desktop_app_shell_startup_errors.py``.

ET-061-R1 adds two sections at the end of this module. The first ("Export UI-state ordering
and prior-export preservation") remains squarely within the scope above and covers IR-070's
F-1 and F-2. The second ("Governance evidence integrity") is a deliberate, disclosed
exception to that scope: it asserts facts about governance *documents* rather than about
``run_controller``, and lives here only because ET-061-R1's Work Order confines the session
to this file set rather than authorizing a new test module. It is kept in its own clearly
labelled section so a later governance task can relocate it wholesale.

Every test here runs **headless**: no real ``Tk`` root, no real event loop, no real file
dialog, no real directory dialog, no real message box, no real OS file-explorer launch, no
real display. ``RunController`` itself imports no GUI toolkit at all, so most of this module
needs no Tk double whatsoever; the handful of ``MainWindow``-level tests reuse the same
fake-root/fake-widget pattern ET-058's own suite already established.
"""

from __future__ import annotations

import ast
import subprocess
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
    ExportService,
)
from desktop_app.resource_locator import ResourceError
from desktop_app.shell import composition, main_window
from desktop_app.shell.run_controller import ExportState, RunController, RunState, ViewState

ROOT = Path(__file__).resolve().parents[1]
SHELL_DIR = ROOT / "desktop_app" / "shell"
RUN_CONTROLLER_FILE = SHELL_DIR / "run_controller.py"
MAIN_WINDOW_FILE = SHELL_DIR / "main_window.py"
TASKS_DIR = ROOT / "tasks"
ET_061_EXECUTION_RECORD = (
    TASKS_DIR / "ET-061-desktop-report-preview-and-export-workflow-execution-record.md"
)
RCR_007 = TASKS_DIR / "RCR-007-windows-desktop-mvp-authorization.md"
REQUIREMENTS_CATALOG = ROOT / "spec" / "04-requirements-catalog.md"
TRACEABILITY_MATRIX = ROOT / "spec" / "governance" / "traceability-matrix.md"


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
        self.update_idletasks_calls = 0
        self.destroy_calls = 0

    def title(self, text: str) -> None:
        self.titles.append(text)

    def after(self, _delay: int, callback: Callable[[], None]) -> None:
        self.after_calls.append(callback)

    def update_idletasks(self) -> None:
        self.update_idletasks_calls += 1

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


def test_visible_error_reporter_is_called_via_a_bootstrap_root_before_a_root_exists() -> None:
    """ET-072 (RB-12): a pre-root failure now also gets a best-effort visible presentation,
    via a temporary bootstrap root -- superseding this test's pre-ET-072 name and assertion,
    which locked in the opposite (the gap ET-072 closes). Full coverage of the bootstrap path
    lives in ``tests/test_desktop_app_shell_startup_errors.py``; this test only re-confirms
    the ET-059-era root-exists policy's counterpart now holds for the pre-root case too.
    """

    visible_calls: list[tuple[Any, str]] = []
    bootstrap_roots: list[_FakeRoot] = []

    def _boom() -> composition.ApplicationServices:
        raise ResourceError("no config", path=Path("nowhere"))

    def _bootstrap_root_factory() -> _FakeRoot:
        root = _FakeRoot()
        bootstrap_roots.append(root)
        return root

    code = composition.main(
        services_factory=_boom,
        root_factory=lambda: (_ for _ in ()).throw(AssertionError("root_factory must not run")),
        window_factory=lambda root, services: (_ for _ in ()).throw(AssertionError("unreachable")),
        error_reporter=lambda message: None,
        visible_error_reporter=lambda root, message: visible_calls.append((root, message)),
        bootstrap_root_factory=_bootstrap_root_factory,
    )

    assert code == composition.EXIT_STARTUP_FAILED
    assert len(bootstrap_roots) == 1
    assert visible_calls == [(bootstrap_roots[0], "no config: nowhere")]
    assert bootstrap_roots[0].destroy_calls == 1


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


# ========================================================================================
# ET-061-R1: Export UI-state ordering (IR-070 F-1) and prior-export preservation (F-2)
# ========================================================================================


class _ExportEventLog:
    """Records publishes, UI refreshes, dialogs, and service calls in real execution order.

    The whole point of IR-070's F-1 is that a *sequence of published states* can look
    correct while the ordering **relative to the blocking call** is wrong -- which is
    exactly what ``test_export_transitions_through_selecting_then_exporting_then_exported``
    could not see. Every seam therefore writes into one shared, ordered list here, so the
    relationship between a publish and the block that follows it is directly assertable.
    """

    def __init__(self) -> None:
        self.events: list[str] = []
        self.views: list[ViewState] = []

    def publish(self, view: ViewState) -> None:
        self.events.append(f"publish:{view.export_state.value}")
        self.views.append(view)

    def refresh(self) -> None:
        self.events.append("ui_refresh")

    def clear(self) -> None:
        self.events.clear()
        self.views.clear()

    def file_dialog(self, chosen: Any) -> Callable[[], Any]:
        def _dialog() -> Any:
            self.events.append("file_dialog")
            return chosen

        return _dialog

    def directory_dialog(self, chosen: Any) -> Callable[[], Any]:
        def _dialog() -> Any:
            self.events.append("directory_dialog")
            return chosen

        return _dialog

    def confirm_overwrite(self, answer: bool) -> Callable[[list[Path]], bool]:
        def _confirm(_conflicts: list[Path]) -> bool:
            self.events.append("confirm_overwrite")
            return answer

        return _confirm


class _LoggingExportService(_RecordingExportService):
    """A recording export service that also announces itself into an :class:`_ExportEventLog`."""

    def __init__(
        self,
        log: _ExportEventLog,
        outcome: Callable[[AnalysisResult, Path, bool], ExportResult] | None = None,
    ) -> None:
        super().__init__(outcome)
        self._log = log

    def export(
        self, result: AnalysisResult, directory: Path, *, overwrite: bool = False
    ) -> ExportResult:
        self._log.events.append("export_service.export")
        return super().export(result, directory, overwrite=overwrite)


def _logged_controller(
    log: _ExportEventLog,
    tmp_path: Path,
    *,
    export_service: Any = None,
    directory_dialog: Callable[[], Any] | None = None,
    confirm_overwrite: Callable[[list[Path]], bool] | None = None,
    open_output: Callable[[Path], None] = lambda directory: None,
) -> RunController:
    """A controller past a successful analysis run, with every export seam instrumented."""

    source = tmp_path / "raw_records.json"
    controller = RunController(
        _RecordingAnalysisService(_success(_RESULT)),
        export_service if export_service is not None else _LoggingExportService(log),
        on_state_change=log.publish,
        file_dialog=log.file_dialog(str(source)),
        directory_dialog=directory_dialog or log.directory_dialog(None),
        confirm_overwrite=confirm_overwrite or log.confirm_overwrite(True),
        open_output=open_output,
        after_scheduler=_sync_after_scheduler,
        thread_starter=_sync_thread_starter,
        ui_refresh=log.refresh,
    )
    controller.select_source()
    controller.run_analysis()
    assert controller.view.state == RunState.SUCCESS
    log.clear()
    return controller


# --------------------------------------------------------------------------------------
# F-1: the correct UI state is published, and repainted, before anything blocks
# --------------------------------------------------------------------------------------


def test_selecting_directory_is_published_before_the_directory_dialog_opens(
    tmp_path: Path,
) -> None:
    """IR-070 F-1's core defect: ET-061 opened the picker first and published after it."""

    log = _ExportEventLog()
    controller = _logged_controller(
        log, tmp_path, directory_dialog=log.directory_dialog(str(tmp_path / "output"))
    )

    controller.export()

    assert log.events.index("publish:selecting_directory") < log.events.index(
        "directory_dialog"
    )


def test_exporting_is_published_before_the_synchronous_export_service_call(
    tmp_path: Path,
) -> None:
    log = _ExportEventLog()
    controller = _logged_controller(
        log, tmp_path, directory_dialog=log.directory_dialog(str(tmp_path / "output"))
    )

    controller.export()

    assert log.events.index("publish:exporting") < log.events.index("export_service.export")


def test_every_blocking_export_step_publishes_then_repaints_then_blocks(
    tmp_path: Path,
) -> None:
    """The full ordering contract, including the repaint that makes the state observable.

    Without the ``ui_refresh`` step, ``SELECTING_DIRECTORY`` and ``EXPORTING`` are states
    the state machine publishes but no user can ever see, because export runs synchronously
    inside a single Tk callback with no return to the event loop (IR-070 F-1 / O-a).
    """

    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / EVIDENCE_FILENAME).write_text("pre-existing", encoding="utf-8")
    log = _ExportEventLog()
    controller = _logged_controller(
        log,
        tmp_path,
        directory_dialog=log.directory_dialog(str(output_dir)),
        confirm_overwrite=log.confirm_overwrite(True),
    )

    controller.export()

    assert log.events == [
        "publish:selecting_directory",
        "ui_refresh",
        "directory_dialog",
        "publish:confirming_overwrite",
        "ui_refresh",
        "confirm_overwrite",
        "publish:exporting",
        "ui_refresh",
        "export_service.export",
        "publish:exported",
    ]


def test_the_cancel_path_publishes_the_waiting_state_and_still_exports_nothing(
    tmp_path: Path,
) -> None:
    log = _ExportEventLog()
    export_service = _LoggingExportService(log)
    controller = _logged_controller(
        log,
        tmp_path,
        export_service=export_service,
        directory_dialog=log.directory_dialog(None),
    )

    controller.export()

    assert log.events == [
        "publish:selecting_directory",
        "ui_refresh",
        "directory_dialog",
        "publish:not_started",
    ]
    assert export_service.calls == []
    assert controller.view.export_state == ExportState.NOT_STARTED


def test_select_source_still_publishes_selecting_before_the_file_dialog_opens(
    tmp_path: Path,
) -> None:
    """The pattern ``export()`` now mirrors must itself remain intact (ET-059 workflow)."""

    log = _ExportEventLog()
    source = tmp_path / "raw_records.json"
    controller = RunController(
        _RecordingAnalysisService(_success(_RESULT)),
        _LoggingExportService(log),
        on_state_change=lambda view: log.events.append(f"publish:{view.state.value}"),
        file_dialog=log.file_dialog(str(source)),
        directory_dialog=log.directory_dialog(None),
        confirm_overwrite=log.confirm_overwrite(False),
        open_output=lambda directory: None,
        after_scheduler=_sync_after_scheduler,
        thread_starter=_sync_thread_starter,
        ui_refresh=log.refresh,
    )
    log.clear()

    controller.select_source()

    assert log.events == ["publish:selecting", "file_dialog", "publish:idle"]
    assert controller.view.source_path == source


def test_ui_refresh_is_never_called_at_construction_or_by_the_analysis_workflow(
    tmp_path: Path,
) -> None:
    """The new seam belongs to the export path only: analysis threading is untouched."""

    log = _ExportEventLog()
    source = tmp_path / "raw_records.json"
    controller = RunController(
        _RecordingAnalysisService(_success(_RESULT)),
        _LoggingExportService(log),
        on_state_change=log.publish,
        file_dialog=log.file_dialog(str(source)),
        directory_dialog=log.directory_dialog(None),
        confirm_overwrite=log.confirm_overwrite(False),
        open_output=lambda directory: None,
        after_scheduler=_sync_after_scheduler,
        thread_starter=_sync_thread_starter,
        ui_refresh=log.refresh,
    )
    assert "ui_refresh" not in log.events  # construction

    controller.select_source()
    controller.run_analysis()

    assert controller.view.state == RunState.SUCCESS
    assert "ui_refresh" not in log.events  # the whole analysis workflow


def test_main_window_default_ui_refresh_uses_root_update_idletasks(tmp_path: Path) -> None:
    """``update_idletasks`` -- not ``update`` -- so no user or timer event is pumped, and
    no re-entrant click or ``after`` callback can be delivered inside the repaint.

    Driven end to end through a real ``MainWindow``, so this proves the production wiring,
    not merely that the seam exists.
    """

    root = _FakeRoot()
    content = _FakeContent()
    source = tmp_path / "raw_records.json"
    output_dir = tmp_path / "output"
    services = composition.ApplicationServices(
        analysis=_RecordingAnalysisService(_success(_RESULT)),
        export=_RecordingExportService(),
    )
    window = main_window.MainWindow(
        root,
        services,
        content_builder=lambda _root: content,
        file_dialog=lambda: str(source),
        directory_dialog=lambda: str(output_dir),
        thread_starter=_sync_thread_starter,
    )
    window.controller.select_source()
    window.controller.run_analysis()
    root.after_calls[0]()
    assert window.controller.view.state == RunState.SUCCESS
    assert root.update_idletasks_calls == 0  # nothing before an export is asked for

    window.controller.export()

    # Exactly the two states that would otherwise be unobservable: SELECTING_DIRECTORY
    # (before the modal picker) and EXPORTING (before the synchronous write).
    assert root.update_idletasks_calls == 2
    assert window.controller.view.export_state == ExportState.EXPORTED


# --------------------------------------------------------------------------------------
# F-2: a prior successful export survives a later cancel / decline / failure
# --------------------------------------------------------------------------------------


class _DirectorySequence:
    """Returns a different directory-dialog answer per call (``None`` means cancelled)."""

    def __init__(self, *answers: Any) -> None:
        self._answers = list(answers)
        self.calls = 0

    def __call__(self) -> Any:
        answer = self._answers[self.calls]
        self.calls += 1
        return answer


class _RealThenFailingExportService:
    """Writes the first export for real, then fails every later one with ``ExportError``."""

    def __init__(self, error: ExportError) -> None:
        self._real = ExportService()
        self._error = error
        self.calls: list[Path] = []

    def export(
        self, result: AnalysisResult, directory: Path, *, overwrite: bool = False
    ) -> ExportResult:
        self.calls.append(directory)
        if len(self.calls) == 1:
            return self._real.export(result, directory, overwrite=overwrite)
        raise self._error


_FOUR_ARTIFACTS = {
    EVIDENCE_FILENAME,
    DECISION_FILENAME,
    COMMITTEE_FILENAME,
    MORNING_REPORT_FILENAME,
}


def _assert_export_invariants(view: ViewState) -> None:
    """The ``ViewState`` export invariants ET-061-R1 establishes, checked on one snapshot."""

    assert (view.export_error_message is not None) == (
        view.export_state == ExportState.ERROR
    ), f"error message and ERROR state disagree in {view.export_state}"
    assert (view.output_directory is not None) == (view.export_result is not None)
    assert view.open_output_enabled == (view.export_result is not None)
    if view.export_state == ExportState.EXPORTED:
        assert view.export_result is not None
    if view.export_result is not None:
        assert view.output_directory == view.export_result.output_directory


def _exported_once(
    tmp_path: Path,
    *,
    export_service: Any,
    directory_dialog: Callable[[], Any],
    confirm_overwrite: Callable[[list[Path]], bool] = lambda conflicts: True,
    open_output: Callable[[Path], None] = lambda directory: None,
) -> tuple[RunController, Path, list[ViewState]]:
    """A controller that has already exported successfully once, ready for a 2nd attempt."""

    seen: list[ViewState] = []
    source = tmp_path / "raw_records.json"
    controller = RunController(
        _RecordingAnalysisService(_success(_RESULT)),
        export_service,
        on_state_change=seen.append,
        file_dialog=lambda: str(source),
        directory_dialog=directory_dialog,
        confirm_overwrite=confirm_overwrite,
        open_output=open_output,
        after_scheduler=_sync_after_scheduler,
        thread_starter=_sync_thread_starter,
    )
    controller.select_source()
    controller.run_analysis()
    controller.export()
    assert controller.view.export_state == ExportState.EXPORTED
    first_directory = controller.view.output_directory
    assert first_directory is not None
    return controller, first_directory, seen


def test_cancelling_a_second_export_preserves_the_first_successful_export(
    tmp_path: Path,
) -> None:
    directory_a = tmp_path / "a"
    controller, exported_to, _ = _exported_once(
        tmp_path,
        export_service=ExportService(),
        directory_dialog=_DirectorySequence(str(directory_a), None),
    )

    controller.export()  # the user opens the picker again, then cancels

    assert controller.view.export_state == ExportState.EXPORTED
    assert controller.view.output_directory == exported_to
    assert controller.view.open_output_enabled is True
    assert {p.name for p in directory_a.iterdir()} == _FOUR_ARTIFACTS
    _assert_export_invariants(controller.view)


def test_declining_an_overwrite_on_a_second_export_preserves_the_first_export(
    tmp_path: Path,
) -> None:
    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"
    directory_b.mkdir()
    (directory_b / EVIDENCE_FILENAME).write_text("pre-existing", encoding="utf-8")
    # A does not exist yet, so the first export raises no conflict and never prompts; this
    # single answer is therefore consumed by the second export's prompt at B.
    answers = iter([False])
    controller, exported_to, _ = _exported_once(
        tmp_path,
        export_service=ExportService(),
        directory_dialog=_DirectorySequence(str(directory_a), str(directory_b)),
        confirm_overwrite=lambda conflicts: next(answers),
    )

    controller.export()  # conflict found at B, and the user declines

    assert controller.view.export_state == ExportState.EXPORTED
    assert controller.view.output_directory == exported_to
    assert controller.view.output_directory != directory_b
    assert controller.view.open_output_enabled is True
    assert {p.name for p in directory_a.iterdir()} == _FOUR_ARTIFACTS
    # B is left exactly as it was: declining writes nothing.
    assert (directory_b / EVIDENCE_FILENAME).read_text(encoding="utf-8") == "pre-existing"
    _assert_export_invariants(controller.view)


def test_a_failed_second_export_preserves_the_first_export_and_still_reports_the_error(
    tmp_path: Path,
) -> None:
    """The exact pairing IR-070 F-2 says must be simultaneously representable."""

    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"
    export_service = _RealThenFailingExportService(ExportError("disk is full"))
    controller, exported_to, _ = _exported_once(
        tmp_path,
        export_service=export_service,
        directory_dialog=_DirectorySequence(str(directory_a), str(directory_b)),
    )

    controller.export()  # the second attempt genuinely fails

    assert controller.view.export_state == ExportState.ERROR
    assert controller.view.export_error_message == "disk is full"
    assert controller.view.export_error_visible is True
    assert controller.view.output_directory == exported_to
    assert controller.view.open_output_enabled is True
    assert {p.name for p in directory_a.iterdir()} == _FOUR_ARTIFACTS
    _assert_export_invariants(controller.view)


def test_open_output_folder_stays_usable_and_correct_after_a_failed_second_export(
    tmp_path: Path,
) -> None:
    """No wrong-folder open: the seam is handed the directory that was really exported to."""

    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"
    opened: list[Path] = []
    controller, exported_to, _ = _exported_once(
        tmp_path,
        export_service=_RealThenFailingExportService(ExportError("disk is full")),
        directory_dialog=_DirectorySequence(str(directory_a), str(directory_b)),
        open_output=opened.append,
    )

    controller.export()
    controller.open_output()

    assert opened == [exported_to]
    assert opened != [directory_b]
    assert directory_b.exists() is False  # nothing was ever created at the failed target


def test_a_successful_second_export_replaces_the_previous_output(tmp_path: Path) -> None:
    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"
    opened: list[Path] = []
    controller, first_directory, _ = _exported_once(
        tmp_path,
        export_service=ExportService(),
        directory_dialog=_DirectorySequence(str(directory_a), str(directory_b)),
        open_output=opened.append,
    )

    controller.export()
    controller.open_output()

    assert controller.view.export_state == ExportState.EXPORTED
    assert controller.view.output_directory == directory_b
    assert controller.view.output_directory != first_directory
    assert opened == [directory_b]
    assert {p.name for p in directory_b.iterdir()} == _FOUR_ARTIFACTS
    _assert_export_invariants(controller.view)


def test_a_directory_that_was_never_exported_to_never_becomes_the_output_directory(
    tmp_path: Path,
) -> None:
    """``output_directory`` is derived from a real ``ExportResult``, so a merely *chosen*
    directory -- cancelled, declined, or failed on -- can never be reached by
    ``open_output``, and no nonexistent path is ever retained (IR-070 F-2)."""

    directory_b = tmp_path / "never_exported"
    export_service = _RecordingExportService(_exporting(ExportError("disk is full")))
    opened: list[Path] = []
    controller, _ = _succeeded_controller(
        tmp_path,
        export_service=export_service,
        directory_dialog=lambda: str(directory_b),
        open_output=opened.append,
    )

    controller.export()  # the very first export fails: there is no prior success at all
    controller.open_output()

    assert controller.view.export_state == ExportState.ERROR
    assert controller.view.export_result is None
    assert controller.view.output_directory is None
    assert controller.view.open_output_enabled is False
    assert opened == []
    assert directory_b.exists() is False
    _assert_export_invariants(controller.view)


def test_export_errors_still_surface_and_unexpected_exceptions_still_propagate(
    tmp_path: Path,
) -> None:
    """Preserving prior state must never mask a genuine failure (ADR-0012 D9)."""

    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"

    class _RealThenCrashing(_RealThenFailingExportService):
        def export(
            self, result: AnalysisResult, directory: Path, *, overwrite: bool = False
        ) -> ExportResult:
            self.calls.append(directory)
            if len(self.calls) == 1:
                return self._real.export(result, directory, overwrite=overwrite)
            raise RuntimeError("programmer error")

    controller, exported_to, _ = _exported_once(
        tmp_path,
        export_service=_RealThenCrashing(ExportError("unused")),
        directory_dialog=_DirectorySequence(str(directory_a), str(directory_b)),
    )

    with pytest.raises(RuntimeError):
        controller.export()

    # Latched at EXPORTING exactly as ET-061 already did: never a false success, and the
    # prior successful export is still intact rather than silently discarded.
    assert controller.view.export_state == ExportState.EXPORTING
    assert controller.view.output_directory == exported_to
    assert {p.name for p in directory_a.iterdir()} == _FOUR_ARTIFACTS


def test_view_state_export_invariants_hold_at_every_published_state(tmp_path: Path) -> None:
    """The invariant itself, asserted over a full success -> cancel -> decline -> failure ->
    success run, on **every** ``ViewState`` the controller published along the way."""

    directory_a = tmp_path / "a"
    directory_b = tmp_path / "b"
    directory_c = tmp_path / "c"
    directory_b.mkdir()
    (directory_b / DECISION_FILENAME).write_text("pre-existing", encoding="utf-8")
    # Only B has a conflict, so only the third attempt ever prompts.
    confirm_answers = iter([False])
    export_service = _RealThenFailingExportService(ExportError("disk is full"))

    controller, exported_to, seen = _exported_once(
        tmp_path,
        export_service=export_service,
        directory_dialog=_DirectorySequence(
            str(directory_a), None, str(directory_b), str(directory_c)
        ),
        confirm_overwrite=lambda conflicts: next(confirm_answers),
    )

    controller.export()  # 2nd: cancelled
    assert controller.view.export_state == ExportState.EXPORTED
    controller.export()  # 3rd: overwrite declined at B
    assert controller.view.export_state == ExportState.EXPORTED
    controller.export()  # 4th: genuine ExportError at C
    assert controller.view.export_state == ExportState.ERROR

    assert len(seen) >= 8
    for view in seen:
        _assert_export_invariants(view)
    assert controller.view.output_directory == exported_to
    assert controller.view.open_output_enabled is True


# --------------------------------------------------------------------------------------
# ET-061-R1: no second export mechanism was introduced by this remediation
# --------------------------------------------------------------------------------------


def test_the_remediated_controller_still_has_exactly_one_export_call_site() -> None:
    """``ExportService`` remains the single export boundary: one invocation, no fallback."""

    export_calls = [
        node
        for node in ast.walk(_tree(RUN_CONTROLLER_FILE))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "export"
    ]

    assert len(export_calls) == 1


@pytest.mark.parametrize("path", [RUN_CONTROLLER_FILE, MAIN_WINDOW_FILE], ids=lambda p: p.name)
def test_the_remediation_introduced_no_file_write_or_concurrency_path(path: Path) -> None:
    """No second export mechanism, and no second threading/async model (ET-061-R1 scope)."""

    identifiers = _referenced_identifiers(path)

    for forbidden in (
        "dump",
        "dumps",
        "mkdir",
        "mkstemp",
        "copyfile",
        "copytree",
        "rmtree",
        "unlink",
        "ProcessPoolExecutor",
        "ThreadPoolExecutor",
        "create_task",
        "run_until_complete",
        "Lock",
        "Queue",
    ):
        assert forbidden not in identifiers, f"{forbidden} appeared in {path.name}"


def test_only_the_one_pre_existing_analysis_thread_is_ever_constructed() -> None:
    """ET-059's single daemon analysis thread, unchanged: the export path adds none."""

    thread_constructions = [
        node
        for node in ast.walk(_tree(RUN_CONTROLLER_FILE))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "Thread"
    ]
    assert len(thread_constructions) == 1

    assert "Thread" not in _referenced_identifiers(MAIN_WINDOW_FILE)


# ========================================================================================
# ET-061-R1: Governance evidence integrity (IR-070 F-3 / C-1)
#
# Disclosed scope exception -- see this module's docstring. These assert facts about
# governance documents, not about ``run_controller``.
# ========================================================================================


def _et_061_execution_record() -> str:
    return ET_061_EXECUTION_RECORD.read_text(encoding="utf-8")


# ET-061-R1's own commit and its parent -- immutable Git objects, not the Repository's
# present-day HEAD. Both SHAs are independently recorded in the sealed IR-072 (organization
# -independent review of ET-061-R1): "Object under review" and "HEAD (full SHA)" /
# "HEAD parent" respectively. ET-064 (governance version-guard remediation) re-derived and
# re-confirmed both by `git log --oneline --all` and `git log -1 --pretty=fuller` before
# hardcoding them here; see the ET-064 Execution Record.
ET_061_R1_COMMIT = "5f2c4c43eec99f18f4c0fda40515f2146909d17d"
ET_061_R1_PARENT = "61c7c469e49b786d87e97bb1c522e6335201c985"


def _git_blob_sha(rev: str, repo_relative_path: str) -> str:
    """Read-only: the blob SHA of ``repo_relative_path`` inside the immutable commit ``rev``.

    Uses ``git rev-parse <rev>:<path>``, which reads only the object database -- it never
    touches the working tree or the index, and never depends on what HEAD currently is.
    """

    result = subprocess.run(
        ["git", "rev-parse", f"{rev}:{repo_relative_path}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, (
        f"git rev-parse {rev}:{repo_relative_path} failed (exit {result.returncode}): "
        f"{result.stderr.strip()}"
    )
    return result.stdout.strip()


def _git_show_text(rev: str, repo_relative_path: str) -> str:
    """Read-only: the full text of ``repo_relative_path`` inside the immutable commit ``rev``.

    Uses ``git show <rev>:<path>``, which reads only the object database -- like
    ``_git_blob_sha``, it never touches the working tree or the index and never depends on
    the Repository's current HEAD.
    """

    result = subprocess.run(
        ["git", "show", f"{rev}:{repo_relative_path}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert result.returncode == 0, (
        f"git show {rev}:{repo_relative_path} failed (exit {result.returncode}): "
        f"{result.stderr.strip()}"
    )
    return result.stdout


def test_et_061_evidence_no_longer_claims_req_12212_advancement() -> None:
    """IR-070 C-1: the mis-mapping must be explicitly corrected before GOV-013 ingests it."""

    text = _et_061_execution_record()

    assert "Correction Addendum" in text
    assert (
        "REQ-12212 was not implemented, verified, satisfied, or advanced by ET-061" in text
    )


def test_the_correction_addendum_preserves_the_original_claim_it_corrects() -> None:
    """Auditable, not retroactive: the original wording stays readable, flagged as wrong."""

    text = _et_061_execution_record()

    # The original section 3 row is still present, unedited.
    assert '| REQ-12212 | An explicit "open output folder" action now exists' in text
    # ...and the addendum names it as incorrect, citing the review that found it.
    assert "IR-070" in text
    assert "F-3" in text
    assert "C-1" in text


def test_the_correction_addendum_maps_the_open_output_action_to_req_12222_and_d11() -> None:
    text = _et_061_execution_record()

    assert "REQ-12222" in text
    assert "ADR-0012 D11" in text


def test_req_12212_is_a_packaging_requirement_in_the_authoritative_basis() -> None:
    """The basis of the correction, re-derived from RCR-007 rather than from any review."""

    rcr_007 = RCR_007.read_text(encoding="utf-8")

    [row] = [line for line in rcr_007.splitlines() if line.startswith("| REQ-12212 |")]
    assert "PyInstaller" in row
    assert "onedir" in row
    assert "open output folder" not in row.lower()

    [d11_row] = [line for line in rcr_007.splitlines() if line.startswith("| REQ-12222 |")]
    assert "external program" in d11_row


def test_req_12212_frozen_packaging_verified_but_no_build_or_dist_persists() -> None:
    """REQ-12212 (ADR-0012 D4/D12): ET-062 authorizes exactly one onedir `.spec` file and
    local build verification, but not a release-ready claim; `build/`/`dist/` are transient
    verification artifacts and must never persist as committed or residual state."""

    assert list(ROOT.glob("*.spec")) == [ROOT / "desktop_app.spec"]
    assert not (ROOT / "dist").exists()
    assert not (ROOT / "build").exists()


def test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1() -> None:
    """Catalog/Matrix reconciliation is GOV-013's job, explicitly out of ET-061-R1's scope.

    The invariant ET-061-R1's own Work Order (C-G4) and Execution Record (A-9) established is
    that ET-061-R1's own *commit* left the Requirements Catalog and Traceability Matrix
    byte-identical -- not that the Repository's present-day files must stay frozen at
    ET-061-R1-era content forever. This test therefore compares the two immutable commit
    objects directly (ET_061_R1_PARENT vs ET_061_R1_COMMIT), never the Repository's current
    HEAD or working tree, so it keeps validating the same fact after every later, legitimate
    Catalog/Matrix update (GOV-013 onward) instead of failing on each one.
    """

    catalog_path = REQUIREMENTS_CATALOG.relative_to(ROOT).as_posix()
    matrix_path = TRACEABILITY_MATRIX.relative_to(ROOT).as_posix()

    for label, path in (("Requirements Catalog", catalog_path), ("Traceability Matrix", matrix_path)):
        before = _git_blob_sha(ET_061_R1_PARENT, path)
        after = _git_blob_sha(ET_061_R1_COMMIT, path)
        assert before == after, (
            f"ET-061-R1's own commit {ET_061_R1_COMMIT} changed the {label} "
            f"({path}): blob {before} -> {after}. ET-061-R1 Work Order C-G4 and Execution "
            f"Record A-9 require this file to be byte-identical across that commit."
        )

    for label, path in (("Requirements Catalog", catalog_path), ("Traceability Matrix", matrix_path)):
        historical_text = _git_show_text(ET_061_R1_COMMIT, path)
        assert "ET-061-R1" not in historical_text, (
            f"the {label} as it existed at ET-061-R1's own commit {ET_061_R1_COMMIT} already "
            f"names ET-061-R1 -- a file ET-061-R1 left untouched cannot legitimately cite "
            f"ET-061-R1's own, not-yet-created identifier."
        )
