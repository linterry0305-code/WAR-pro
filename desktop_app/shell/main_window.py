"""Minimal Tkinter main window for the Desktop MVP (ET-058, ADR-0012 D3, REQ-12201).

This module is the only place in the Repository that imports a GUI toolkit, and Tkinter --
CPython's standard library -- is the only toolkit it may import (ADR-0012 D3 rejects PySide,
PyQt, wxPython, Kivy, Electron, web frameworks, and WebView by name). No third-party
dependency is added: the ADR-0008 / RCR-001 eight-package closure is untouched.

What this window is: a shell. It receives an already-built ``ApplicationServices`` bundle,
sets a title, and renders one static placeholder. What it is not: a workflow. There is no
input selection, no validation presentation, no report preview, and no export interaction --
each is a separately authorized later stage of ADR-0012's sequence, and nothing here may be
read as implying any of them exists.

Import inertness (ET-058 Work Order section 12): importing this module creates no ``Tk``
root, no widget, and no service, and enters no event loop. ``Tk()`` is constructed only by
:func:`create_root`, and ``mainloop()`` only by :meth:`MainWindow.start`, both of which run
on the explicit startup path in ``desktop_app.shell.composition``.

Resource resolution is deliberately absent: this module holds no ``Path(__file__)``
derivation, never reads ``sys.frozen`` or ``sys._MEIPASS``, and never consults the working
directory. Resolution belongs to ``desktop_app.resource_locator`` alone (ADR-0012 D7), and
the Shell reaches it only indirectly, through ``AnalysisService``'s default (ET-057).
"""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import TclError, ttk
from typing import TYPE_CHECKING, Any, Callable

if TYPE_CHECKING:  # Import-time inert: no runtime import, and no cycle with composition.
    from desktop_app.shell.composition import ApplicationServices

WINDOW_TITLE = "WAR Pro"

PLACEHOLDER_TEXT = (
    "WAR Pro Desktop - shell skeleton.\n\n"
    "This window is a composition and startup skeleton only. Raw Records selection, "
    "validation presentation, report preview, and artifact export are not implemented "
    "here; each is a separately authorized later stage."
)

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


def build_placeholder_content(root: Any) -> Any:
    """Render the window's single static widget and return it.

    Separated from :class:`MainWindow` so the window's own contract -- title, injected
    services, content built exactly once -- is testable headlessly with a fake root, while
    the real ``ttk`` widget construction stays in one narrow, replaceable function.
    """

    label = ttk.Label(root, text=PLACEHOLDER_TEXT, justify="left", padding=16)
    label.pack(fill="both", expand=True)
    return label


def report_startup_error(message: str) -> None:
    """Write a startup failure to ``stderr``, readably, exactly once.

    The message is the caught exception's own text (ADR-0012 D9, REQ-12208): it is neither
    replaced by a generic string nor discarded. This is the *startup* fatal-error seam only
    -- the user-facing validation and error presentation surface is a later stage, and this
    function must not be mistaken for it.
    """

    sys.stderr.write(f"WAR Pro could not start: {message}\n")


class MainWindow:
    """The Desktop MVP's root shell: composed dependencies in, one window out.

    The services are **injected**. This class constructs no ``AnalysisService``, no
    ``ExportService``, and no ``ResourceLocator``, and it holds no second orchestration path
    -- REQ-12220 keeps sequencing in ``AnalysisService`` alone, and REQ-12219 keeps business
    logic out of presentation code entirely.

    Construction runs no analysis and writes no artifact. Nothing is scheduled, no thread is
    started, and no external URL or process is launched (REQ-12222).
    """

    def __init__(
        self,
        root: Any,
        services: ApplicationServices,
        *,
        content_builder: Callable[[Any], Any] = build_placeholder_content,
    ) -> None:
        self._root = root
        self._services = services
        root.title(WINDOW_TITLE)
        self._content = content_builder(root)

    @property
    def services(self) -> ApplicationServices:
        """The injected dependency bundle, exposed for the later stages that will use it."""

        return self._services

    def start(self) -> None:
        """Enter the Tk event loop; returns when the user closes the window."""

        self._root.mainloop()
