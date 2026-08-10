"""Composition root and startup sequence for the Desktop Shell (ET-058).

Two responsibilities, both deliberately small:

- :func:`build_services` is the **single** composition root. It is the one place production
  dependencies are constructed, and it is called from :func:`main` at startup time -- never
  at module import, never as a default argument value, never from a widget.
- :func:`main` is the startup sequence and the startup error boundary: compose, create the
  root window, build the shell, enter the event loop; and on a startup failure, fail closed
  with a readable message and a non-zero exit code.

``AnalysisService`` is constructed with **no** ``config_dir``, so the locator-supplied
default that ET-057 established is the path actually exercised (ADR-0012 D7, REQ-12213).
The Shell therefore contains no second resource resolver: no ``ResourceLocator``
construction, no ``Path(__file__)`` derivation, no working-directory guess, and no
executable-directory fallback. ``ResourceError`` is imported only to be *caught*.

Nothing here runs a pipeline or writes an artifact. Startup composes and presents; the
four-stage run stays where REQ-12220 put it, behind ``AnalysisService``'s single call site,
and no later stage's behaviour is simulated or claimed.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Sequence

from desktop_app.application import AnalysisService, ExportService
from desktop_app.resource_locator import ResourceError
from desktop_app.shell.main_window import (
    GUI_STARTUP_ERRORS,
    MainWindow,
    create_root,
    report_startup_error,
    show_error_dialog,
)

EXIT_OK = 0
EXIT_STARTUP_FAILED = 1

STARTUP_FAILURES: tuple[type[BaseException], ...] = (
    ResourceError,
    ValueError,
    OSError,
) + GUI_STARTUP_ERRORS
"""Exactly the failure types startup can fail closed on, enumerated rather than caught wide.

``ResourceError`` is the Locator's fail-closed signal for a missing or incomplete packaged
``config/`` set; ``ValueError`` and ``OSError`` are what the four V1 engines already raise on
invalid or unreadable configuration (ADR-0012 D9); ``GUI_STARTUP_ERRORS`` covers a root or
widget that cannot be created. Anything else propagates untouched -- a bare ``except`` or an
``except Exception`` here would hide exactly the defects a fail-closed startup exists to
surface.
"""


@dataclass(frozen=True)
class ApplicationServices:
    """The production dependencies the Shell needs, built once per startup.

    Frozen: once composed, the bundle cannot be swapped out from under the window that holds
    it, so "which service instance is this window using?" has one answer for the process's
    lifetime.
    """

    analysis: AnalysisService
    export: ExportService


def build_services() -> ApplicationServices:
    """Construct the production dependencies -- the one composition root (ET-058 section 11).

    ``AnalysisService()`` takes no arguments on purpose: its own constructor resolves the
    config directory through the Resource Locator, per instance and fail-closed (ET-057). A
    ``config_dir`` supplied from here would bypass that seam and re-introduce a second
    resolution path, which ADR-0012 D7 forbids.

    This function performs no I/O of its own: it creates no directory, reads no file, and
    writes nothing. Whatever the services touch, they touch inside their own constructors.
    """

    return ApplicationServices(analysis=AnalysisService(), export=ExportService())


def main(
    argv: Sequence[str] | None = None,
    *,
    services_factory: Callable[[], ApplicationServices] = build_services,
    root_factory: Callable[[], Any] = create_root,
    window_factory: Callable[[Any, ApplicationServices], Any] = MainWindow,
    error_reporter: Callable[[str], None] = report_startup_error,
    visible_error_reporter: Callable[[Any, str], None] = show_error_dialog,
    bootstrap_root_factory: Callable[[], Any] = create_root,
) -> int:
    """Start the Desktop Shell and return a process exit code.

    Ordering is deliberate: services are composed **before** any GUI object exists, so a
    missing or incomplete packaged ``config/`` set fails before a window has been shown --
    never after, and never into a window that looks ready but cannot run anything.

    Returns ``EXIT_OK`` only when the window was created and the event loop exited normally;
    any startup failure returns ``EXIT_STARTUP_FAILED``. No fallback configuration is
    substituted, no partially built service is used, and the event loop is not entered on a
    failed startup. A root that was already created is destroyed before returning.

    Every default here is the production one; the factory parameters exist so the whole
    sequence -- including each failure path -- is verifiable with no display attached.

    ``visible_error_reporter`` (ET-059, IR-060 O-10 / RB-12) is attempted on **every**
    startup failure: when a root already exists at the point of failure (a
    window-construction failure), it is shown on that root, which is then destroyed exactly
    as before ET-072. When no root exists yet (a pre-root failure -- ``services_factory`` or
    ``root_factory`` itself raising), ``bootstrap_root_factory`` (ET-072, RB-12) supplies a
    temporary Tk root used only to host the dialog; it is withdrawn and then destroyed
    immediately afterward and is never shown as, or mistaken for, the application's real
    window. ``error_reporter`` (``stderr``) is unconditional and fires in every case
    regardless of whether either visible-presentation attempt succeeds -- a failure creating,
    presenting through, or destroying the bootstrap root (no display, or a test double
    standing in for a real one) is swallowed here, deliberately and narrowly, because it
    decorates the authoritative fail-closed signal rather than being it.
    """

    del argv  # ET-058 defines no command-line surface; accepted for entry-point symmetry.

    root: Any = None
    try:
        services = services_factory()
        root = root_factory()
        window = window_factory(root, services)
    except STARTUP_FAILURES as exc:
        message = str(exc)
        if root is not None:
            try:
                visible_error_reporter(root, message)
            except Exception:
                pass
            root.destroy()
        else:
            bootstrap_root: Any = None
            try:
                bootstrap_root = bootstrap_root_factory()
                try:
                    bootstrap_root.withdraw()
                except Exception:
                    pass
                visible_error_reporter(bootstrap_root, message)
            except Exception:
                pass
            finally:
                if bootstrap_root is not None:
                    try:
                        bootstrap_root.destroy()
                    except Exception:
                        pass
        error_reporter(message)
        return EXIT_STARTUP_FAILED

    window.start()
    return EXIT_OK
