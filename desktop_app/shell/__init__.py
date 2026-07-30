"""Presentation (shell) layer for the Windows Desktop MVP (ET-058, ADR-0012 Phase K item 3).

Importing this package is inert. No ``Tk`` root, no widget, no event loop, no service, and no
filesystem resource resolution happens here or in any module it re-exports from; startup runs
only when :func:`desktop_app.shell.composition.main` is called explicitly, which the entry
point ``python -m desktop_app`` does and nothing else does.
"""

from desktop_app.shell.composition import (
    EXIT_OK,
    EXIT_STARTUP_FAILED,
    ApplicationServices,
    build_services,
    main,
)
from desktop_app.shell.main_window import MainWindow, create_root

__all__ = [
    "EXIT_OK",
    "EXIT_STARTUP_FAILED",
    "ApplicationServices",
    "MainWindow",
    "build_services",
    "create_root",
    "main",
]
