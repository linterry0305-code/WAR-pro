"""Validation, Report Preview, and Export workflow run controller (ET-059/ET-061/ET-061-R1,
ADR-0012 D8/D9/D10/D11, REQ-12205..12211/12221/12222).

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

ET-061-R1 (remediating IR-070 F-1 and F-2) adds two disciplines to the export workflow and
changes no other behaviour:

**Publish-then-refresh-then-block (F-1).** Every export step that is about to block --
on a modal dialog, or on the synchronous ``ExportService`` call -- publishes its UI state
*first*, then calls the injected ``ui_refresh`` seam, and only then blocks. This mirrors
``select_source``'s already-correct ordering. ``ui_refresh``'s production implementation is
``root.update_idletasks`` (``MainWindow``), which flushes pending redraws **without**
pumping user or timer events: no second button click and no ``after`` callback can be
delivered inside it, so this introduces no re-entrancy and no new concurrency path. Export
remains synchronous on the Tk main thread exactly as ET-061 disclosed; ADR-0012 D10
continues to constrain only the four-stage pipeline call, which is unchanged.

**Coherent export-outcome group (F-2).** ``ViewState``'s export fields are split into two
groups that are independently coherent rather than one group patched a field at a time:

* *attempt progress* -- ``export_state`` plus ``export_error_message``, describing the most
  recent export **attempt**;
* *last successful export* -- ``export_result``, describing the most recent **successful**
  export, with ``output_directory`` derived from it rather than stored alongside it.

A cancelled, declined, or failed attempt therefore can no longer destroy, or silently
mis-point, the record of a prior successful export: ``export()`` captures an
:class:`_ExportSnapshot` of the whole outcome group before it starts and restores that
whole group atomically on cancel or decline, and the ``ExportError`` path restores it while
publishing ``ERROR`` -- so an export error and a still-valid prior output directory are
simultaneously and correctly representable. Only a genuinely successful export replaces
``export_result``. Because ``output_directory`` is *derived* from ``export_result``, no
directory that was never successfully exported to can ever be reachable by
``open_output()``.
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

UiRefresh = Callable[[], None]
"""Gives the just-published :class:`ViewState` a genuine chance to appear on screen before
the caller blocks (ET-061-R1, remediating IR-070 F-1).

The production implementation is ``root.update_idletasks`` (see ``MainWindow``): it flushes
pending redraws only. It deliberately does **not** pump user or timer events, so it can
neither deliver a second button click nor run an ``after``-scheduled callback re-entrantly
-- it makes a published state visible, and does nothing else. The default is a no-op, so a
controller constructed without a real window (every headless test, and any future non-Tk
host) behaves exactly as before."""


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
    """An immutable snapshot ``MainWindow`` renders. Never mutated -- always replaced.

    The four export fields form **two independently coherent groups** (ET-061-R1,
    remediating IR-070 F-2), and every transition replaces a whole group, never one field:

    * *attempt progress* -- ``export_state`` and ``export_error_message``, describing the
      most recent export **attempt**. Invariant: ``export_error_message is not None`` if and
      only if ``export_state is ExportState.ERROR``.
    * *last successful export* -- ``export_result``, describing the most recent
      **successful** export, with :attr:`output_directory` derived from it. Invariants:
      ``output_directory is not None`` if and only if ``export_result is not None`` if and
      only if :attr:`open_output_enabled`; and ``export_state is ExportState.EXPORTED``
      implies ``export_result is not None``.

    The two groups are deliberately orthogonal, because an export **error** and a **still
    valid prior output directory** are both true at the same time after a failed second
    attempt, and the state model must be able to say so. The reverse -- forcing
    ``export_result is not None`` to imply ``export_state is ExportState.EXPORTED`` -- would
    make that pairing unrepresentable and is therefore not the invariant adopted here; see
    the ET-061-R1 Execution Record, "ViewState Invariant", for the full reasoning.
    """

    state: RunState
    source_path: Path | None = None
    result: AnalysisResult | None = None
    error_message: str | None = None
    export_state: ExportState = ExportState.NOT_STARTED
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
    def output_directory(self) -> Path | None:
        """The directory of the most recent **successful** export, or ``None``.

        Derived, never stored (ET-061-R1): the only value this can ever take is one an
        :class:`ExportResult` returned by a completed ``ExportService.export`` call, so a
        directory that was merely *chosen* -- and then cancelled, declined, or failed on --
        is structurally unable to reach this property or :meth:`RunController.open_output`.
        """

        return self.export_result.output_directory if self.export_result is not None else None

    @property
    def open_output_enabled(self) -> bool:
        """The explicit "open output folder" action is available only once an export has
        actually completed -- never before, and never automatically triggered.

        Gated on the *last successful export*, not on the current attempt's progress
        (ET-061-R1, remediating IR-070 F-2): cancelling a folder picker, declining an
        overwrite, or failing a later export changes nothing on disk about an earlier
        successful export, so none of them may take this action away.
        """

        return self.export_result is not None


@dataclass(frozen=True)
class _ExportSnapshot:
    """The whole export-outcome group of one :class:`ViewState`, captured atomically.

    Taken before an export attempt begins and republished unchanged if that attempt is
    cancelled or declined, so a new attempt can never leave the export group half-updated
    (ET-061-R1, remediating IR-070 F-2). This is the export-side equivalent of
    :meth:`RunController.select_source`'s existing ``current_path`` restore.
    """

    export_state: ExportState
    export_result: ExportResult | None
    export_error_message: str | None

    @classmethod
    def of(cls, view: ViewState) -> "_ExportSnapshot":
        return cls(
            export_state=view.export_state,
            export_result=view.export_result,
            export_error_message=view.export_error_message,
        )

    def restored_onto(self, view: ViewState) -> ViewState:
        return dataclasses.replace(
            view,
            export_state=self.export_state,
            export_result=self.export_result,
            export_error_message=self.export_error_message,
        )


def _default_thread_starter(target: Callable[[], None]) -> None:
    threading.Thread(target=target, daemon=True).start()


def _default_ui_refresh() -> None:
    """No window attached: nothing to repaint, and nothing else this seam may do."""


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
        ui_refresh: UiRefresh = _default_ui_refresh,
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
        self._ui_refresh = ui_refresh
        self._clock = clock
        self._view = ViewState(state=RunState.IDLE)
        self._on_state_change(self._view)

    @property
    def view(self) -> ViewState:
        return self._view

    def _publish(self, view: ViewState) -> None:
        self._view = view
        self._on_state_change(view)

    def _publish_then_refresh(self, view: ViewState) -> None:
        """Publish a state that is about to be followed by a blocking call, and let it show.

        The only difference from :meth:`_publish` is the ``ui_refresh`` call afterwards --
        which is exactly what makes ``SELECTING_DIRECTORY`` and ``EXPORTING`` observable
        rather than dead strings (ET-061-R1, remediating IR-070 F-1 and Observation O-a).
        """

        self._publish(view)
        self._ui_refresh()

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

        Ordering (ET-061-R1, remediating IR-070 F-1): each about-to-block step publishes
        its state and refreshes the UI *before* it blocks, mirroring :meth:`select_source`.

        Prior-export preservation (ET-061-R1, remediating IR-070 F-2): the whole export
        outcome group is snapshotted before the attempt begins and restored atomically if
        the attempt is cancelled or declined, so an abandoned attempt cannot take away an
        earlier successful export whose files are still sitting on disk untouched.
        """

        if not self._view.export_enabled:
            return

        snapshot = _ExportSnapshot.of(self._view)

        self._publish_then_refresh(
            dataclasses.replace(
                self._view,
                export_state=ExportState.SELECTING_DIRECTORY,
                export_error_message=None,
            )
        )
        chosen = self._directory_dialog()
        if chosen is None:
            self._publish(snapshot.restored_onto(self._view))
            return

        directory = Path(chosen)
        conflicts = [
            directory / name for name in _EXPORT_FILENAMES if (directory / name).exists()
        ]
        if conflicts:
            self._publish_then_refresh(
                dataclasses.replace(
                    self._view, export_state=ExportState.CONFIRMING_OVERWRITE
                )
            )
            if not self._confirm_overwrite(conflicts):
                self._publish(snapshot.restored_onto(self._view))
                return
            self._run_export(snapshot, directory, overwrite=True)
        else:
            self._run_export(snapshot, directory, overwrite=False)

    def _run_export(
        self, snapshot: _ExportSnapshot, directory: Path, *, overwrite: bool
    ) -> None:
        self._publish_then_refresh(
            dataclasses.replace(self._view, export_state=ExportState.EXPORTING)
        )
        result = self._view.result
        assert result is not None  # export_enabled already guarantees a completed run

        try:
            export_result = self._export_service.export(result, directory, overwrite=overwrite)
        except ExportError as exc:
            # The error is surfaced in full, and the *prior* successful export (if any) is
            # restored alongside it: a failed attempt on directory B neither invents an
            # output at B nor destroys the still-valid output at A (IR-070 F-2).
            self._publish(
                dataclasses.replace(
                    snapshot.restored_onto(self._view),
                    export_state=ExportState.ERROR,
                    export_error_message=str(exc),
                )
            )
            return

        # Only a genuinely completed export replaces the last-successful-export group.
        self._publish(
            dataclasses.replace(
                self._view,
                export_state=ExportState.EXPORTED,
                export_result=export_result,
                export_error_message=None,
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
