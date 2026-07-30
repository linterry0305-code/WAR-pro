"""Tkinter main window for the Desktop MVP (ET-058/ET-059/ET-061/ET-061-R1,
ADR-0012 D3/D8/D11, REQ-12201).

This module is the only place in the Repository that imports a GUI toolkit, and Tkinter --
CPython's standard library -- is the only toolkit it may import (ADR-0012 D3 rejects PySide,
PyQt, wxPython, Kivy, Electron, web frameworks, and WebView by name). No third-party
dependency is added: the ADR-0008 / RCR-001 eight-package closure is untouched.

What this window is, as of ET-061: a shell with a complete Validation -> Report Preview ->
Export -> Overwrite Confirmation -> Explicit Open Output Action workflow -- select a Raw
Records JSON file, trigger one analysis run, preview the resulting Markdown report, export
it to a user-chosen folder (confirming before any overwrite), and open that folder on
explicit request. What it is still not: a standalone packaged program -- packaging,
installation, and release remain separately authorized later stages of ADR-0012's sequence,
and nothing here may be read as implying any of them exists. The workflow logic itself
(state transitions, error classification, threading, export orchestration) lives in
``desktop_app.shell.run_controller``, which imports no GUI toolkit at all; this module only
renders what that controller publishes and forwards user actions to it. This module never
reads a raw ``AnalysisResult`` field directly (no ``morning_report_markdown``,
``evidence_set``, ``decision_brief``, or ``committee_report`` identifier appears here) --
preview content is exposed only through ``ViewState.report_preview_text``, so this module
never needs to know ``AnalysisResult``'s own shape.

Import inertness (ET-058 Work Order section 12, extended by ET-059/ET-061): importing this
module creates no ``Tk`` root, no widget, and no service, opens no file dialog, shows no
message box, launches no external program, and enters no event loop. ``Tk()`` is
constructed only by :func:`create_root`, and ``mainloop()`` only by
:meth:`MainWindow.start`, both of which run on the explicit startup path in
``desktop_app.shell.composition``.

Resource resolution is deliberately absent: this module holds no ``Path(__file__)``
derivation, never reads ``sys.frozen`` or ``sys._MEIPASS``, and never consults the working
directory. Resolution belongs to ``desktop_app.resource_locator`` alone (ADR-0012 D7), and
the Shell reaches it only indirectly, through ``AnalysisService``'s default (ET-057).

``os.startfile`` (ET-061) is the sole, narrow exception to this Repository's otherwise
blanket no-external-launch boundary: ADR-0012 D11 explicitly authorizes exactly one
explicit, user-clicked "open output folder" action, and it appears only in
:func:`open_output_folder` below -- never at import time, never automatically, and never
anywhere else in ``desktop_app/`` (see ``tests/test_desktop_app_shell.py``'s
``test_no_desktop_module_launches_an_external_program``, which narrows its prohibition to
this one function rather than removing it).
"""

from __future__ import annotations

import os
import sys
import tkinter as tk
from pathlib import Path
from tkinter import TclError, filedialog, messagebox, ttk
from typing import TYPE_CHECKING, Any, Callable

from desktop_app.shell.run_controller import (
    AfterScheduler,
    ConfirmOverwrite,
    DirectoryDialog,
    FileDialog,
    OpenOutput,
    RunController,
    ThreadStarter,
    UiRefresh,
    ViewState,
)

if TYPE_CHECKING:  # Import-time inert: no runtime import, and no cycle with composition.
    from desktop_app.shell.composition import ApplicationServices

WINDOW_TITLE = "WAR Pro"

PLACEHOLDER_TEXT = (
    "WAR Pro Desktop.\n\n"
    "Select a Raw Records JSON file below, run the analysis, preview the report, and "
    "export it to a folder you choose. Building a standalone program from this code, and "
    "publishing it, are separately authorized later stages, not implemented here."
)

RAW_RECORDS_FILETYPES = (("Raw Records JSON", "*.json"), ("All files", "*.*"))

GUI_STARTUP_ERRORS: tuple[type[BaseException], ...] = (TclError,)
"""GUI failures the startup boundary treats as fail-closed startup failures.

Kept here rather than in ``composition`` so that the toolkit's exception taxonomy stays in
the one module that imports the toolkit. It is deliberately narrow: a ``TclError`` is what
Tk raises when a root or a widget cannot be created (no window station, no display, a bad
option). Anything broader would be the catch-all the Work Order's error-boundary rules
forbid.
"""


def create_root() -> tk.Tk:
    """Create the real Tk root window.

    Called only from the startup path, never at import time, and never by tests -- the
    startup entry point accepts this callable as an injectable seam precisely so the whole
    startup sequence stays verifiable with no display attached.
    """

    return tk.Tk()


class ShellView:
    """The validation workflow's real Tk widgets: built once, updated on every state change.

    Construction only lays widgets out; it starts nothing (REQ-12206 no-auto-analysis) and
    performs no resource resolution, no file I/O, and no service call. :meth:`update` is
    the sole way the widgets change afterward, always driven by a
    :class:`~desktop_app.shell.run_controller.ViewState` published by
    :class:`~desktop_app.shell.run_controller.RunController` -- this class holds no run
    state of its own and makes no state-transition decision.

    Not directly exercised by the automated headless suite for its own ``ttk`` statements,
    the same disclosed evidence boundary ET-058's ``build_placeholder_content`` already
    carried (IR-060 Observation O-3): a real display is required to construct real ``ttk``
    widgets, so this class is verified by construction-and-wiring tests against a fake
    root/fake widget factory, not by rendering a live window in CI.
    """

    def __init__(self, root: Any) -> None:
        info = ttk.Label(root, text=PLACEHOLDER_TEXT, justify="left", padding=(16, 16, 16, 4))
        info.pack(fill="x")

        controls = ttk.Frame(root, padding=(16, 4, 16, 4))
        controls.pack(fill="x")
        self.select_button = ttk.Button(controls, text="Select Raw Records File...")
        self.select_button.pack(side="left")
        self.run_button = ttk.Button(controls, text="Run Analysis")
        self.run_button.pack(side="left", padx=(8, 0))

        self.source_label = ttk.Label(root, text="", padding=(16, 0, 16, 4), justify="left")
        self.source_label.pack(fill="x")
        self.status_label = ttk.Label(root, text="", padding=(16, 0, 16, 4), justify="left")
        self.status_label.pack(fill="x")
        self.error_label = ttk.Label(
            root, text="", padding=(16, 0, 16, 16), justify="left", wraplength=480
        )
        self.error_label.pack(fill="x")

        preview_label = ttk.Label(root, text="Report preview:", padding=(16, 0, 16, 0), justify="left")
        preview_label.pack(fill="x")
        self.preview_text = tk.Text(root, height=10, width=60, state="disabled", wrap="word")
        self.preview_text.pack(fill="both", expand=True, padx=16, pady=(0, 4))

        export_controls = ttk.Frame(root, padding=(16, 4, 16, 4))
        export_controls.pack(fill="x")
        self.export_button = ttk.Button(export_controls, text="Export Report...")
        self.export_button.pack(side="left")
        self.open_output_button = ttk.Button(export_controls, text="Open Output Folder")
        self.open_output_button.pack(side="left", padx=(8, 0))

        self.export_status_label = ttk.Label(
            root, text="", padding=(16, 0, 16, 4), justify="left"
        )
        self.export_status_label.pack(fill="x")
        self.export_error_label = ttk.Label(
            root, text="", padding=(16, 0, 16, 16), justify="left", wraplength=480
        )
        self.export_error_label.pack(fill="x")

    def update(self, view: ViewState) -> None:
        """Render one :class:`ViewState`. Never called from anywhere but the main thread."""

        self.select_button.configure(state="normal" if view.select_enabled else "disabled")
        self.run_button.configure(state="normal" if view.action_enabled else "disabled")
        self.source_label.configure(
            text=f"Source: {view.source_path}" if view.source_visible else "Source: (none selected)"
        )
        self.status_label.configure(text=view.status_text)
        self.error_label.configure(text=view.error_message if view.error_visible else "")

        self.preview_text.configure(state="normal")
        self.preview_text.delete("1.0", "end")
        if view.preview_visible:
            self.preview_text.insert("1.0", view.report_preview_text)
        self.preview_text.configure(state="disabled")

        self.export_button.configure(state="normal" if view.export_enabled else "disabled")
        self.open_output_button.configure(
            state="normal" if view.open_output_enabled else "disabled"
        )
        self.export_status_label.configure(text=view.export_status_text)
        self.export_error_label.configure(
            text=view.export_error_message if view.export_error_visible else ""
        )


def build_placeholder_content(root: Any) -> Any:
    """Build and lay out the window's real widgets; return the :class:`ShellView` handle.

    Kept under its original ET-058 name for import compatibility -- the returned object is
    no longer a single static placeholder, but a live view :class:`MainWindow` wires to a
    :class:`~desktop_app.shell.run_controller.RunController` immediately afterward.
    """

    return ShellView(root)


def create_file_dialog() -> Any:
    """The production Raw Records file-selection seam: the real Tk file-open dialog.

    Returns the chosen path, or an empty string when the user cancels (``askopenfilename``'s
    own convention), normalized to ``None`` for :class:`RunController`. Never invoked at
    import time or from any startup path -- only from a user-triggered
    ``RunController.select_source`` call.
    """

    chosen = filedialog.askopenfilename(title="Select Raw Records JSON", filetypes=RAW_RECORDS_FILETYPES)
    return chosen or None


def create_directory_dialog() -> Any:
    """The production output-folder-selection seam: the real Tk directory-choose dialog.

    Returns the chosen directory, or an empty string when the user cancels
    (``askdirectory``'s own convention), normalized to ``None`` for :class:`RunController`.
    Never invoked at import time or from any startup path -- only from a user-triggered
    ``RunController.export`` call, and only once a successful analysis result exists.
    """

    chosen = filedialog.askdirectory(title="Select Output Folder")
    return chosen or None


def confirm_overwrite_dialog(conflicts: list[Path]) -> bool:
    """The production overwrite-confirmation seam (ADR-0012 D8): a real Tk yes/no prompt.

    Lists every already-existing target file by name; returns ``True`` only on an explicit
    "Yes". Invoked only when :class:`RunController` has already found a real conflict --
    never speculatively, and never before a directory has been chosen.
    """

    names = "\n".join(path.name for path in conflicts)
    return messagebox.askyesno(
        "WAR Pro",
        "The following file(s) already exist in the selected folder and will be "
        f"overwritten:\n\n{names}\n\nContinue?",
    )


def open_output_folder(directory: Path) -> None:
    """The production "open output folder" seam (ADR-0012 D11): the OS file explorer.

    Invoked only by ``RunController.open_output``, itself only reachable after a
    successful export, and only in direct response to the user's own button click --
    never automatically, and never before a real output directory exists.
    """

    os.startfile(str(directory))  # noqa: S606 -- Windows Desktop MVP; explicit user action only


def report_startup_error(message: str) -> None:
    """Write a startup failure to ``stderr``, readably, exactly once.

    The message is the caught exception's own text (ADR-0012 D9, REQ-12208): it is neither
    replaced by a generic string nor discarded. This is the *startup* fatal-error seam --
    unconditional, and the authoritative fail-closed signal alongside the non-zero exit
    code. :func:`show_error_dialog` is a best-effort, additional, visible presentation
    layered on top of this one; it never replaces it.
    """

    sys.stderr.write(f"WAR Pro could not start: {message}\n")


def show_error_dialog(root: Any, message: str) -> None:
    """Best-effort, visible startup-failure presentation on an already-created root (ET-059).

    Only ever called by ``desktop_app.shell.composition.main`` when a root was already
    successfully constructed before the failure occurred (a window-construction failure,
    not a pre-root failure) -- never before a root exists, and never by constructing a
    second, unmanaged root of its own (ADR-0012 non-goals; Work Order §15). It decorates the
    existing root, then that root is destroyed exactly as before.

    A failure inside this function (no display, a broken Tk state, or -- in the test
    suite -- a fake root standing in for a real one) is deliberately swallowed by the
    caller, not here: the unconditional ``stderr`` write and the non-zero exit code are the
    authoritative fail-closed signal and fire regardless of whether this decorative layer
    succeeds.
    """

    messagebox.showerror("WAR Pro", f"WAR Pro could not start:\n\n{message}", parent=root)


class MainWindow:
    """The Desktop MVP's root shell: composed dependencies in, one window out.

    The services are **injected**. This class constructs no ``AnalysisService``, no
    ``ExportService``, and no ``ResourceLocator``, and it holds no second orchestration or
    export path -- REQ-12220 keeps analysis sequencing in ``AnalysisService`` alone, ET-061
    keeps writing in ``ExportService`` alone, and REQ-12219 keeps business logic out of
    presentation code entirely. The one ``RunController`` it builds (ET-059/ET-061) is the
    *only* place this window calls into either service, and only in response to a user
    action -- never at construction.

    Construction runs no analysis, exports nothing, and opens no external program. Nothing
    is scheduled, no thread is started, and no external URL or process is launched except in
    response to the user's own later "Open Output Folder" click (REQ-12222, ADR-0012 D11).
    """

    def __init__(
        self,
        root: Any,
        services: ApplicationServices,
        *,
        content_builder: Callable[[Any], Any] = build_placeholder_content,
        controller_factory: Callable[..., RunController] = RunController,
        file_dialog: FileDialog | None = None,
        directory_dialog: DirectoryDialog | None = None,
        confirm_overwrite: ConfirmOverwrite | None = None,
        open_output: OpenOutput | None = None,
        after_scheduler: AfterScheduler | None = None,
        thread_starter: ThreadStarter | None = None,
        ui_refresh: UiRefresh | None = None,
    ) -> None:
        self._root = root
        self._services = services
        root.title(WINDOW_TITLE)
        self._content = content_builder(root)

        controller_kwargs: dict[str, Any] = {
            "on_state_change": self._render,
            "file_dialog": file_dialog or create_file_dialog,
            "directory_dialog": directory_dialog or create_directory_dialog,
            "confirm_overwrite": confirm_overwrite or confirm_overwrite_dialog,
            "open_output": open_output or open_output_folder,
            "after_scheduler": after_scheduler or (lambda callback: root.after(0, callback)),
            # ET-061-R1 (IR-070 F-1): flush pending redraws so a state published just
            # before a blocking dialog or the synchronous export is actually seen.
            # ``update_idletasks`` -- not ``update`` -- is deliberate: it repaints without
            # pumping user or timer events, so it can deliver no second click and run no
            # ``after`` callback, and therefore adds no re-entrancy and no threading model.
            "ui_refresh": ui_refresh or (lambda: root.update_idletasks()),
        }
        if thread_starter is not None:
            controller_kwargs["thread_starter"] = thread_starter
        self._controller = controller_factory(
            services.analysis, services.export, **controller_kwargs
        )

        select_button = getattr(self._content, "select_button", None)
        if select_button is not None:
            select_button.configure(command=self._controller.select_source)
        run_button = getattr(self._content, "run_button", None)
        if run_button is not None:
            run_button.configure(command=self._controller.run_analysis)
        export_button = getattr(self._content, "export_button", None)
        if export_button is not None:
            export_button.configure(command=self._controller.export)
        open_output_button = getattr(self._content, "open_output_button", None)
        if open_output_button is not None:
            open_output_button.configure(command=self._controller.open_output)

    def _render(self, view: ViewState) -> None:
        update = getattr(self._content, "update", None)
        if update is not None:
            update(view)

    @property
    def services(self) -> ApplicationServices:
        """The injected dependency bundle, exposed for the later stages that will use it."""

        return self._services

    @property
    def controller(self) -> RunController:
        """The run controller, exposed for tests and for the later stages that will use it."""

        return self._controller

    def start(self) -> None:
        """Enter the Tk event loop; returns when the user closes the window."""

        self._root.mainloop()
