"""Validation-workflow run controller: source selection, user-triggered analysis, and
deterministic UI state (ET-059, ADR-0012 D9/D10/D21, REQ-12205/12206/12207/12208/12221).

This module is GUI-agnostic by design and imports no GUI toolkit -- it is not among the
files ``main_window.py`` alone is permitted to import ``tkinter`` for, and it never will
be. ``MainWindow`` renders whatever :class:`ViewState` this controller publishes; this
module never touches a widget.

``AnalysisService`` (ET-054) remains the Desktop MVP's single orchestration call site
(REQ-12220): this controller calls ``analyze_file`` exactly once per user-triggered run
and reimplements no pipeline stage, no scoring rule, and no validation rule of its own
(REQ-12219). It constructs no ``ExportService`` call and no ``ResourceLocator`` -- export
interaction and a second resource-resolution path are both out of this Work Order's scope.

Threading (ADR-0012 D10, REQ-12221): the pipeline call runs through an injected
``thread_starter`` seam (the real one is a daemon ``threading.Thread``) so the caller
(``MainWindow``) is never blocked. The worker thread touches no view state and calls no
``on_state_change`` directly; its result or exception is handed back through an injected
``after_scheduler`` seam (the real one is ``root.after``), so every state publication that
follows a background run still happens on the Tk main thread, never from the worker.

Only two known failure families are classified into a UI-visible error state:
``AnalysisError`` (a named pipeline stage failed after starting -- a *runtime* failure) and
plain ``ValueError``/``OSError`` (raised directly by ``JsonFileAdapter.load`` before any
stage starts -- a *validation* failure of the input file itself). Nothing else is caught
here: an exception outside that enumerated pair propagates on the worker thread exactly as
it would with no controller in the way at all -- Python's default ``threading.excepthook``
prints it, unswallowed, and the view stays in ``RUNNING`` rather than reporting a false
success. This mirrors ``desktop_app.shell.composition``'s own ``STARTUP_FAILURES`` doctrine
(enumerate narrowly, never catch-all) rather than inventing a second, wider error taxonomy.
"""

from __future__ import annotations

import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Callable

from desktop_app.application.analysis_service import (
    AnalysisError,
    AnalysisResult,
    AnalysisService,
)

FileDialog = Callable[[], "Path | str | None"]
"""Returns the chosen path, or ``None`` if the user cancelled. Never invoked at import time
or from any startup path -- only from :meth:`RunController.select_source`, itself only
called in response to a user action."""

AfterScheduler = Callable[[Callable[[], None]], None]
"""Marshals a callback onto the Tk main thread (the real one is ``root.after``). Every
state publication that can be triggered from the worker thread goes through this seam."""

ThreadStarter = Callable[[Callable[[], None]], None]
"""Starts ``target`` running independently of the caller (the real one starts a daemon
``threading.Thread``). Tests inject a synchronous fake so no test depends on real
concurrency, timing, or sleep."""


class RunState(str, Enum):
    """The workflow's six deterministic states (no state is representable outside this set)."""

    IDLE = "idle"
    SELECTING = "selecting"
    RUNNING = "running"
    SUCCESS = "success"
    VALIDATION_ERROR = "validation_error"
    RUNTIME_ERROR = "runtime_error"


_STATUS_TEXT: dict[RunState, str] = {
    RunState.IDLE: "Select a Raw Records JSON file, then run the analysis.",
    RunState.SELECTING: "Waiting for file selection...",
    RunState.RUNNING: "Running analysis...",
    RunState.SUCCESS: "Analysis complete.",
    RunState.VALIDATION_ERROR: "The selected file could not be read.",
    RunState.RUNTIME_ERROR: "The analysis run failed.",
}


@dataclass(frozen=True)
class ViewState:
    """An immutable snapshot ``MainWindow`` renders. Never mutated -- always replaced."""

    state: RunState
    source_path: Path | None = None
    result: AnalysisResult | None = None
    error_message: str | None = None

    @property
    def status_text(self) -> str:
        return _STATUS_TEXT[self.state]

    @property
    def error_visible(self) -> bool:
        return self.state in (RunState.VALIDATION_ERROR, RunState.RUNTIME_ERROR)

    @property
    def source_visible(self) -> bool:
        return self.source_path is not None

    @property
    def select_enabled(self) -> bool:
        """Selecting a new file is blocked only while a run is actually in flight."""

        return self.state not in (RunState.SELECTING, RunState.RUNNING)

    @property
    def action_enabled(self) -> bool:
        """Analysis can be triggered only with a source chosen and no run already active."""

        return self.source_path is not None and self.state not in (
            RunState.SELECTING,
            RunState.RUNNING,
        )


def _default_thread_starter(target: Callable[[], None]) -> None:
    threading.Thread(target=target, daemon=True).start()


def _default_clock() -> datetime:
    return datetime.now(timezone.utc)


class RunController:
    """Owns workflow state; ``MainWindow`` renders it and forwards user actions here.

    Construction publishes exactly one initial ``IDLE`` state and does nothing else: no
    file dialog is opened, no thread is started, and ``analysis_service`` is never called
    (REQ-12206's "no auto-analysis" extends unbroken from ET-058's Shell into this
    controller). Every later transition is caused only by :meth:`select_source` or
    :meth:`run_analysis`, both of which only a user-driven callback invokes.
    """

    def __init__(
        self,
        analysis_service: AnalysisService,
        *,
        on_state_change: Callable[[ViewState], None],
        file_dialog: FileDialog,
        after_scheduler: AfterScheduler,
        thread_starter: ThreadStarter = _default_thread_starter,
        clock: Callable[[], datetime] = _default_clock,
    ) -> None:
        self._analysis_service = analysis_service
        self._on_state_change = on_state_change
        self._file_dialog = file_dialog
        self._after_scheduler = after_scheduler
        self._thread_starter = thread_starter
        self._clock = clock
        self._view = ViewState(state=RunState.IDLE)
        self._on_state_change(self._view)

    @property
    def view(self) -> ViewState:
        return self._view

    def _publish(self, view: ViewState) -> None:
        self._view = view
        self._on_state_change(view)

    def select_source(self) -> None:
        """Open the file dialog. A no-op while a run is in flight (§ ``select_enabled``)."""

        if not self._view.select_enabled:
            return

        current_path = self._view.source_path
        self._publish(ViewState(state=RunState.SELECTING, source_path=current_path))

        chosen = self._file_dialog()
        if chosen is None:
            # Cancelled: not an error. Returns to idle with whatever was selected before.
            self._publish(ViewState(state=RunState.IDLE, source_path=current_path))
            return

        self._publish(ViewState(state=RunState.IDLE, source_path=Path(chosen)))

    def run_analysis(self) -> None:
        """Trigger exactly one ``AnalysisService.analyze_file`` call on a worker thread.

        A no-op while already running or with nothing selected (§ ``action_enabled``) --
        this is the repeated-click / re-entrancy guard. Any prior error message is
        discarded the instant a new run starts, since :class:`ViewState` is always
        replaced wholesale, never patched in place.
        """

        if not self._view.action_enabled:
            return

        source_path = self._view.source_path
        assert source_path is not None  # action_enabled already guarantees this

        self._publish(ViewState(state=RunState.RUNNING, source_path=source_path))
        self._thread_starter(self._make_worker(source_path))

    def _make_worker(self, source_path: Path) -> Callable[[], None]:
        def worker() -> None:
            as_of = self._clock()
            try:
                result = self._analysis_service.analyze_file(source_path, as_of)
            except AnalysisError as exc:
                self._deliver(self._runtime_error(source_path, str(exc)))
            except (ValueError, OSError) as exc:
                self._deliver(self._validation_error(source_path, str(exc)))
            else:
                self._deliver(self._success(source_path, result))

        return worker

    def _deliver(self, apply_result: Callable[[], None]) -> None:
        self._after_scheduler(apply_result)

    def _success(self, source_path: Path, result: AnalysisResult) -> Callable[[], None]:
        def apply() -> None:
            self._publish(
                ViewState(state=RunState.SUCCESS, source_path=source_path, result=result)
            )

        return apply

    def _validation_error(self, source_path: Path, message: str) -> Callable[[], None]:
        def apply() -> None:
            self._publish(
                ViewState(
                    state=RunState.VALIDATION_ERROR,
                    source_path=source_path,
                    error_message=message,
                )
            )

        return apply

    def _runtime_error(self, source_path: Path, message: str) -> Callable[[], None]:
        def apply() -> None:
            self._publish(
                ViewState(
                    state=RunState.RUNTIME_ERROR,
                    source_path=source_path,
                    error_message=message,
                )
            )

        return apply
