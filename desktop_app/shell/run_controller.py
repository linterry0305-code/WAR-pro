"""Validation, Report Preview, and Export workflow run controller (ET-059/ET-061,
ADR-0012 D8/D9/D10/D11, REQ-12205..12212/12221).

This module is GUI-agnostic by design and imports no GUI toolkit -- it is not among the
files ``main_window.py`` alone is permitted to import ``tkinter`` for, and it never will
be. ``MainWindow`` renders whatever :class:`ViewState` this controller publishes; this
module never touches a widget.

``AnalysisService`` (ET-054) remains the Desktop MVP's single orchestration call site
(REQ-12220): this controller calls ``analyze_file`` exactly once per user-triggered run
and reimplements no pipeline stage, no scoring rule, and no validation rule of its own
(REQ-12219). ``ExportService`` (ET-055) remains the single export boundary (ET-061): this
controller calls ``export`` at most once per user-triggered export action and writes no
file of its own -- its only file-system touch is a read-only ``Path.exists()`` conflict
check (against the four fixed filenames ``ExportService`` itself already names), used
solely to decide whether an overwrite-confirmation prompt is required before delegating
the actual write to ``ExportService``.

Threading (ADR-0012 D10, REQ-12221): the pipeline call runs through an injected
``thread_starter`` seam (the real one is a daemon ``threading.Thread``) so the caller
(``MainWindow``) is never blocked. The worker thread touches no view state and calls no
``on_state_change`` directly; its result or exception is handed back through an injected
``after_scheduler`` seam (the real one is ``root.after``), so every state publication that
follows a background run still happens on the Tk main thread, never from the worker.
Export (ET-061) is deliberately **not** threaded: ADR-0012 D10 requires only the four-stage
pipeline call to run off the main thread, and writing four already-computed artifacts to a
local directory is a small, fast operation, not a scoring computation -- reusing the
threading machinery for it would add a second concurrency path for no disclosed benefit.

Only two known failure families are classified into a UI-visible error state for analysis:
``AnalysisError`` (a named pipeline stage failed after starting -- a *runtime* failure) and
plain ``ValueError``/``OSError`` (raised directly by ``JsonFileAdapter.load`` before any
stage starts -- a *validation* failure of the input file itself). Export failures are
classified narrowly the same way: only ``ExportError`` (``ExportService``'s own fail-closed
signal) becomes a UI-visible export-error state; anything else propagates unswallowed.
Nothing else is caught anywhere in this module: an exception outside an enumerated pair
propagates on whichever thread raised it exactly as it would with no controller in the way
at all -- this mirrors ``desktop_app.shell.composition``'s own ``STARTUP_FAILURES``
doctrine (enumerate narrowly, never catch-all) rather than inventing a second, wider error
taxonomy.
"""

from __future__ import annotations

import dataclasses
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
from desktop_app.application.export_service import (
    COMMITTEE_FILENAME,
    DECISION_FILENAME,
    EVIDENCE_FILENAME,
    MORNING_REPORT_FILENAME,
    ExportError,
    ExportResult,
    ExportService,
)

_EXPORT_FILENAMES: tuple[str, ...] = (
    EVIDENCE_FILENAME,
    DECISION_FILENAME,
    COMMITTEE_FILENAME,
    MORNING_REPORT_FILENAME,
)
"""The exact four fixed filenames ``ExportService`` writes. Used only to read-only-check
which files already exist at a chosen directory, so the overwrite-confirmation prompt
(ADR-0012 D8) can be shown *before* any write is attempted -- never to decide *how* to
write, which stays exclusively ``ExportService``'s job."""

FileDialog = Callable[[], "Path | str | None"]
"""Returns the chosen path, or ``None`` if the user cancelled. Never invoked at import time
or from any startup path -- only from :meth:`RunController.select_source`, itself only
called in response to a user action."""

DirectoryDialog = Callable[[], "Path | str | None"]
"""Returns the chosen output directory, or ``None`` if the user cancelled. Never invoked at
import time or from any startup path -- only from :meth:`RunController.export`, itself only
called in response to a user action, and only once a successful analysis result exists."""

ConfirmOverwrite = Callable[[list[Path]], bool]
"""Asks the user whether to overwrite the given already-existing target files; returns
``True`` to proceed, ``False`` to cancel. Invoked only when a real conflict was found, and
only in response to the user's own export action -- never automatically."""

OpenOutput = Callable[[Path], None]
"""Opens the given, just-exported output directory in the OS file explorer (ADR-0012 D11).
Invoked only from :meth:`RunController.open_output`, itself only called in response to a
direct, in-the-moment user action -- never automatically, and never before an export has
actually completed successfully."""

AfterScheduler = Callable[[Callable[[], None]], None]
"""Marshals a callback onto the Tk main thread (the real one is ``root.after``). Every
state publication that can be triggered from the worker thread goes through this seam."""

ThreadStarter = Callable[[Callable[[], None]], None]
"""Starts ``target`` running independently of the caller (the real one starts a daemon
``threading.Thread``). Tests inject a synchronous fake so no test depends on real
concurrency, timing, or sleep."""


class RunState(str, Enum):
    """The analysis workflow's six deterministic states (no state is representable outside
    this set). Export progress is tracked separately by :class:`ExportState` -- it is only
    ever meaningful while ``state`` is ``SUCCESS``, and a fresh analysis run always starts
    a brand new :class:`ViewState`, implicitly resetting any prior export progress."""

    IDLE = "idle"
    SELECTING = "selecting"
    RUNNING = "running"
    SUCCESS = "success"
    VALIDATION_ERROR = "validation_error"
    RUNTIME_ERROR = "runtime_error"


class ExportState(str, Enum):
    """The export workflow's five deterministic states, meaningful only while the
    analysis ``RunState`` is ``SUCCESS``. Reset to ``NOT_STARTED`` implicitly whenever a
    new analysis run reaches any terminal state, since :class:`ViewState` is always
    replaced wholesale by the analysis worker, never patched."""

    NOT_STARTED = "not_started"
    SELECTING_DIRECTORY = "selecting_directory"
    CONFIRMING_OVERWRITE = "confirming_overwrite"
    EXPORTING = "exporting"
    EXPORTED = "exported"
    ERROR = "error"


_STATUS_TEXT: dict[RunState, str] = {
    RunState.IDLE: "Select a Raw Records JSON file, then run the analysis.",
    RunState.SELECTING: "Waiting for file selection...",
    RunState.RUNNING: "Running analysis...",
    RunState.SUCCESS: "Analysis complete.",
    RunState.VALIDATION_ERROR: "The selected file could not be read.",
    RunState.RUNTIME_ERROR: "The analysis run failed.",
}

_EXPORT_STATUS_TEXT: dict[ExportState, str] = {
    ExportState.NOT_STARTED: "",
    ExportState.SELECTING_DIRECTORY: "Waiting for output folder selection...",
    ExportState.CONFIRMING_OVERWRITE: "Waiting for overwrite confirmation...",
    ExportState.EXPORTING: "Exporting report...",
    ExportState.EXPORTED: "Report exported.",
    ExportState.ERROR: "The export failed.",
}


@dataclass(frozen=True)
class ViewState:
    """An immutable snapshot ``MainWindow`` renders. Never mutated -- always replaced."""

    state: RunState
    source_path: Path | None = None
    result: AnalysisResult | None = None
    error_message: str | None = None
    export_state: ExportState = ExportState.NOT_STARTED
    output_directory: Path | None = None
    export_result: ExportResult | None = None
    export_error_message: str | None = None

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

    @property
    def preview_visible(self) -> bool:
        """A report preview exists only once an analysis run has actually succeeded."""

        return self.state == RunState.SUCCESS and self.result is not None

    @property
    def report_preview_text(self) -> str:
        """The completed run's Markdown Report, or ``""`` when nothing has succeeded yet.

        Reads only through this property -- never a raw ``AnalysisResult`` field name --
        so presentation code never needs to know ``AnalysisResult``'s own shape.
        """

        return self.result.morning_report_markdown if self.result is not None else ""

    @property
    def export_enabled(self) -> bool:
        """Export can be triggered only after a successful run, with no export already
        in flight. Re-export (a different folder, or retrying after an error) is allowed:
        this is not a one-shot action, mirroring ``action_enabled``'s own retry-after-error
        allowance for analysis."""

        return self.state == RunState.SUCCESS and self.export_state not in (
            ExportState.SELECTING_DIRECTORY,
            ExportState.CONFIRMING_OVERWRITE,
            ExportState.EXPORTING,
        )

    @property
    def export_status_text(self) -> str:
        return _EXPORT_STATUS_TEXT[self.export_state]

    @property
    def export_error_visible(self) -> bool:
        return self.export_state == ExportState.ERROR

    @property
    def open_output_enabled(self) -> bool:
        """The explicit "open output folder" action is available only once an export has
        actually completed -- never before, and never automatically triggered."""

        return self.export_state == ExportState.EXPORTED


def _default_thread_starter(target: Callable[[], None]) -> None:
    threading.Thread(target=target, daemon=True).start()


def _default_clock() -> datetime:
    return datetime.now(timezone.utc)


class RunController:
    """Owns workflow state; ``MainWindow`` renders it and forwards user actions here.

    Construction publishes exactly one initial ``IDLE`` state and does nothing else: no
    file dialog is opened, no thread is started, and neither ``analysis_service`` nor
    ``export_service`` is ever called (REQ-12206's "no auto-analysis" extends unbroken from
    ET-058 into this controller, and no auto-export exists either). Every later transition
    is caused only by :meth:`select_source`, :meth:`run_analysis`, :meth:`export`, or
    :meth:`open_output`, each only ever invoked by a user-driven callback.
    """

    def __init__(
        self,
        analysis_service: AnalysisService,
        export_service: ExportService,
        *,
        on_state_change: Callable[[ViewState], None],
        file_dialog: FileDialog,
        directory_dialog: DirectoryDialog,
        confirm_overwrite: ConfirmOverwrite,
        open_output: OpenOutput,
        after_scheduler: AfterScheduler,
        thread_starter: ThreadStarter = _default_thread_starter,
        clock: Callable[[], datetime] = _default_clock,
    ) -> None:
        self._analysis_service = analysis_service
        self._export_service = export_service
        self._on_state_change = on_state_change
        self._file_dialog = file_dialog
        self._directory_dialog = directory_dialog
        self._confirm_overwrite = confirm_overwrite
        self._open_output_action = open_output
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

    # ------------------------------------------------------------------------------
    # Analysis workflow (ET-059, unchanged)
    # ------------------------------------------------------------------------------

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
        this is the repeated-click / re-entrancy guard. Any prior error message, and any
        prior export progress, is discarded the instant a new run starts, since
        :class:`ViewState` is always replaced wholesale, never patched in place.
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

    # ------------------------------------------------------------------------------
    # Report Preview and Export workflow (ET-061)
    # ------------------------------------------------------------------------------

    def export(self) -> None:
        """Trigger one export attempt of the current successful result.

        A no-op unless a successful result exists and no export is already in flight
        (§ ``export_enabled``). Opens the directory-selection dialog; a cancelled
        selection is not an error and returns silently to ``NOT_STARTED``, mirroring
        :meth:`select_source`'s own cancel behaviour. If any of the four fixed target
        filenames already exists at the chosen directory, an overwrite confirmation is
        requested (ADR-0012 D8) before anything is written; declining is not an error
        either. The actual write is always delegated to the injected ``ExportService``
        -- this method never opens a file for writing itself.
        """

        if not self._view.export_enabled:
            return

        chosen = self._directory_dialog()
        self._publish(
            dataclasses.replace(self._view, export_state=ExportState.SELECTING_DIRECTORY)
        )
        if chosen is None:
            self._publish(
                dataclasses.replace(self._view, export_state=ExportState.NOT_STARTED)
            )
            return

        directory = Path(chosen)
        conflicts = [
            directory / name for name in _EXPORT_FILENAMES if (directory / name).exists()
        ]
        if conflicts:
            self._publish(
                dataclasses.replace(
                    self._view,
                    export_state=ExportState.CONFIRMING_OVERWRITE,
                    output_directory=directory,
                )
            )
            if not self._confirm_overwrite(conflicts):
                self._publish(
                    dataclasses.replace(self._view, export_state=ExportState.NOT_STARTED)
                )
                return
            self._run_export(directory, overwrite=True)
        else:
            self._run_export(directory, overwrite=False)

    def _run_export(self, directory: Path, *, overwrite: bool) -> None:
        self._publish(
            dataclasses.replace(
                self._view, export_state=ExportState.EXPORTING, output_directory=directory
            )
        )
        result = self._view.result
        assert result is not None  # export_enabled already guarantees a completed run

        try:
            export_result = self._export_service.export(result, directory, overwrite=overwrite)
        except ExportError as exc:
            self._publish(
                dataclasses.replace(
                    self._view,
                    export_state=ExportState.ERROR,
                    export_error_message=str(exc),
                )
            )
            return

        self._publish(
            dataclasses.replace(
                self._view,
                export_state=ExportState.EXPORTED,
                output_directory=export_result.output_directory,
                export_result=export_result,
            )
        )

    def open_output(self) -> None:
        """Open the just-exported output directory (ADR-0012 D11).

        A no-op unless an export has actually completed (§ ``open_output_enabled``).
        Never invoked automatically -- only ever called in response to a direct user
        action forwarded by ``MainWindow``.
        """

        if not self._view.open_output_enabled:
            return

        directory = self._view.output_directory
        assert directory is not None  # open_output_enabled already guarantees this
        self._open_output_action(directory)
