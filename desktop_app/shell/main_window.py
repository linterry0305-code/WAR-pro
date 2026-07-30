"""Tkinter main window for the Desktop MVP (ET-058/ET-059, ADR-0012 D3, REQ-12201).

This module is the only place in the Repository that imports a GUI toolkit, and Tkinter --
CPython's standard library -- is the only toolkit it may import (ADR-0012 D3 rejects PySide,
PyQt, wxPython, Kivy, Electron, web frameworks, and WebView by name). No third-party
dependency is added: the ADR-0008 / RCR-001 eight-package closure is untouched.

What this window is, as of ET-059: a shell plus a minimal validation workflow -- select a
Raw Records JSON file, trigger one analysis run, see a deterministic success or error
state. What it is still not: report preview or export interaction -- each remains a
separately authorized later stage of ADR-0012's sequence, and nothing here may be read as
implying either exists. The workflow logic itself (state transitions, error
classification, threading) lives in ``desktop_app.shell.run_controller``, which imports no
GUI toolkit at all; this module only renders what that controller publishes.

Import inertness (ET-058 Work Order section 12, extended by ET-059): importing this module
creates no ``Tk`` root, no widget, and no service, opens no file dialog, shows no message
box, and enters no event loop. ``Tk()`` is constructed only by :func:`create_root`, and
``mainloop()`` only by :meth:`MainWindow.start`, both of which run on the explicit startup
path in ``desktop_app.shell.composition``.

Resource resolution is deliberately absent: this module holds no ``Path(__file__)``
derivation, never reads ``sys.frozen`` or ``sys._MEIPASS``, and never consults the working
directory. Resolution belongs to ``desktop_app.resource_locator`` alone (ADR-0012 D7), and
the Shell reaches it only indirectly, through ``AnalysisService``'s default (ET-057).
"""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import TclError, filedialog, messagebox, ttk
from typing import TYPE_CHECKING, Any, Callable

from desktop_app.shell.run_controller import (
    AfterScheduler,
    FileDialog,
    RunController,
    ThreadStarter,
    ViewState,
)

if TYPE_CHECKING:  # Import-time inert: no runtime import, and no cycle with composition.
    from desktop_app.shell.composition import ApplicationServices

WINDOW_TITLE = "WAR Pro"

PLACEHOLDER_TEXT = (
    "WAR Pro Desktop.\n\n"
    "Select a Raw Records JSON file below and run the analysis. Report preview and "
    "artifact export are not implemented here; each is a separately authorized later stage."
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

    def update(self, view: ViewState) -> None:
        """Render one :class:`ViewState`. Never called from anywhere but the main thread."""

        self.select_button.configure(state="normal" if view.select_enabled else "disabled")
        self.run_button.configure(state="normal" if view.action_enabled else "disabled")
        self.source_label.configure(
            text=f"Source: {view.source_path}" if view.source_visible else "Source: (none selected)"
        )
        self.status_label.configure(text=view.status_text)
        self.error_label.configure(text=view.error_message if view.error_visible else "")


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
    ``ExportService``, and no ``ResourceLocator``, and it holds no second orchestration path
    -- REQ-12220 keeps sequencing in ``AnalysisService`` alone, and REQ-12219 keeps business
    logic out of presentation code entirely. The one ``RunController`` it builds (ET-059) is
    the *only* place this window calls into ``AnalysisService``, and only in response to a
    user action -- never at construction.

    Construction runs no analysis and writes no artifact. Nothing is scheduled, no thread is
    started, and no external URL or process is launched (REQ-12222).
    """

    def __init__(
        self,
        root: Any,
        services: ApplicationServices,
        *,
        content_builder: Callable[[Any], Any] = build_placeholder_content,
        controller_factory: Callable[..., RunController] = RunController,
        file_dialog: FileDialog | None = None,
        after_scheduler: AfterScheduler | None = None,
        thread_starter: ThreadStarter | None = None,
    ) -> None:
        self._root = root
        self._services = services
        root.title(WINDOW_TITLE)
        self._content = content_builder(root)

        controller_kwargs: dict[str, Any] = {
            "on_state_change": self._render,
            "file_dialog": file_dialog or create_file_dialog,
            "after_scheduler": after_scheduler or (lambda callback: root.after(0, callback)),
        }
        if thread_starter is not None:
            controller_kwargs["thread_starter"] = thread_starter
        self._controller = controller_factory(services.analysis, **controller_kwargs)

        select_button = getattr(self._content, "select_button", None)
        if select_button is not None:
            select_button.configure(command=self._controller.select_source)
        run_button = getattr(self._content, "run_button", None)
        if run_button is not None:
            run_button.configure(command=self._controller.run_analysis)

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
