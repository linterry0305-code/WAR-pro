"""ET-058: Desktop Shell skeleton, composition root, and application entry point.

Scope of this module: import inertness, dependency composition, successful startup behaviour,
and the static boundaries ADR-0012 fixes (Tkinter only, no second resource resolver, no
network, no packaging). The fail-closed startup paths live in
``tests/test_desktop_app_shell_startup_errors.py``.

Every test here runs **headless**: no real ``Tk`` root is ever created, no real event loop is
ever entered, and nothing depends on a display, a window station, or human interaction. The
startup sequence is exercised through the four factory seams ``main()`` exposes.

Static guards read the production sources through ``ast`` rather than as raw text, so a
prohibition is asserted against the *code* and can never be satisfied -- or broken -- by prose
in a docstring that merely names the thing being prohibited.
"""

from __future__ import annotations

import ast
import importlib
import sys
from pathlib import Path
from types import ModuleType
from typing import Any, Callable

import pytest

from desktop_app.resource_locator import CONFIG_DIR_NAME
from desktop_app.shell import composition
from desktop_app.shell.main_window import (
    PLACEHOLDER_TEXT,
    WINDOW_TITLE,
    MainWindow,
)

ROOT = Path(__file__).resolve().parents[1]
DESKTOP_APP_DIR = ROOT / "desktop_app"
SHELL_DIR = DESKTOP_APP_DIR / "shell"

NEW_PRODUCTION_FILES = (
    SHELL_DIR / "__init__.py",
    SHELL_DIR / "composition.py",
    SHELL_DIR / "main_window.py",
    SHELL_DIR / "run_controller.py",
    DESKTOP_APP_DIR / "__main__.py",
)

SHELL_AND_ENTRY_POINT_FILES = NEW_PRODUCTION_FILES

SHELL_MODULE_NAMES = (
    "desktop_app.shell",
    "desktop_app.shell.composition",
    "desktop_app.shell.main_window",
)

ALL_DESKTOP_APP_SOURCES = tuple(sorted(DESKTOP_APP_DIR.rglob("*.py")))


# --------------------------------------------------------------------------------------
# Headless doubles
# --------------------------------------------------------------------------------------


class _FakeRoot:
    """A recording stand-in for ``tkinter.Tk``: no window, no display, no event loop."""

    def __init__(self) -> None:
        self.titles: list[str] = []
        self.mainloop_calls = 0
        self.destroy_calls = 0

    def title(self, text: str) -> None:
        self.titles.append(text)

    def mainloop(self) -> None:
        self.mainloop_calls += 1

    def destroy(self) -> None:
        self.destroy_calls += 1


class _FakeWindow:
    """A recording stand-in for :class:`MainWindow` that keeps what it was handed."""

    def __init__(self, root: Any, services: Any) -> None:
        self.root = root
        self.services = services
        self.start_calls = 0

    def start(self) -> None:
        self.start_calls += 1
        self.root.mainloop()


def _window_factory(created: list[_FakeWindow]) -> Callable[[Any, Any], _FakeWindow]:
    def factory(root: Any, services: Any) -> _FakeWindow:
        window = _FakeWindow(root, services)
        created.append(window)
        return window

    return factory


def _root_factory(created: list[_FakeRoot]) -> Callable[[], _FakeRoot]:
    def factory() -> _FakeRoot:
        root = _FakeRoot()
        created.append(root)
        return root

    return factory


def _spy_service(constructed: list[Any]) -> type:
    """A service double that records construction and refuses to do any work at startup.

    Every method a later stage will eventually call raises: a successful startup is therefore
    positive proof that startup ran no analysis and wrote no artifact, rather than an
    assertion that a particular call was absent.
    """

    class _Spy:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            self.args = args
            self.kwargs = kwargs
            constructed.append(self)

        def analyze(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("startup must not run an analysis")

        def analyze_file(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("startup must not run an analysis")

        def export(self, *args: Any, **kwargs: Any) -> Any:
            raise AssertionError("startup must not export an artifact")

    return _Spy


class _ForbiddenService:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        raise AssertionError("no service may be constructed here")


def _reimport(monkeypatch: pytest.MonkeyPatch, *names: str) -> list[ModuleType]:
    """Import the named modules from scratch, restoring ``sys.modules`` on teardown.

    ``monkeypatch.delitem`` is used rather than a bare ``del`` so no later test inherits a
    half-populated module table -- the hygiene gap IR-056 recorded as its Observation O-5.
    """

    for name in list(sys.modules):
        if name == "desktop_app" or name.startswith("desktop_app."):
            monkeypatch.delitem(sys.modules, name)
    return [importlib.import_module(name) for name in names]


def _simulate_frozen_without_resources(
    monkeypatch: pytest.MonkeyPatch, neutral: Path
) -> None:
    """Put the process in the Locator's frozen mode with no resolvable resource root.

    Any resource resolution performed while this is in effect raises ``ResourceError``, which
    is what makes the import-inertness assertions below proofs rather than restatements.
    """

    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(neutral / "no_resources" / "app.exe"))
    monkeypatch.delattr(sys, "_MEIPASS", raising=False)


# --------------------------------------------------------------------------------------
# Static-analysis helpers
# --------------------------------------------------------------------------------------


def _tree(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _referenced_identifiers(path: Path) -> set[str]:
    """Every name, attribute, and imported module the file's *code* touches."""

    identifiers: set[str] = set()
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Name):
            identifiers.add(node.id)
        elif isinstance(node, ast.Attribute):
            identifiers.add(node.attr)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                identifiers.add(alias.name)
                identifiers.update(alias.name.split("."))
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            identifiers.add(module)
            identifiers.update(module.split("."))
            for alias in node.names:
                identifiers.add(alias.name)
    return identifiers


def _imported_modules(path: Path) -> set[str]:
    modules: set[str] = set()
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
    return modules


def _module_level_calls(path: Path) -> set[str]:
    """Callables invoked while the module is being imported, definitions excluded."""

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
# Import inertness
# --------------------------------------------------------------------------------------


def test_importing_shell_modules_creates_no_tk_root(monkeypatch: pytest.MonkeyPatch) -> None:
    import tkinter

    def _forbidden_tk(*args: Any, **kwargs: Any) -> Any:
        raise AssertionError("importing a shell module must not create a Tk root")

    monkeypatch.setattr(tkinter, "Tk", _forbidden_tk)

    modules = _reimport(monkeypatch, *SHELL_MODULE_NAMES)

    assert [module.__name__ for module in modules] == list(SHELL_MODULE_NAMES)


def test_importing_the_entry_point_module_creates_no_tk_root(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import tkinter

    def _forbidden_tk(*args: Any, **kwargs: Any) -> Any:
        raise AssertionError("importing the entry point must not create a Tk root")

    monkeypatch.setattr(tkinter, "Tk", _forbidden_tk)

    (module,) = _reimport(monkeypatch, "desktop_app.__main__")

    assert module.main is not None


def test_importing_shell_modules_enters_no_event_loop(monkeypatch: pytest.MonkeyPatch) -> None:
    import tkinter

    def _forbidden_mainloop(*args: Any, **kwargs: Any) -> Any:
        raise AssertionError("import must not enter an event loop")

    monkeypatch.setattr(tkinter.Misc, "mainloop", _forbidden_mainloop)

    modules = _reimport(monkeypatch, *SHELL_MODULE_NAMES, "desktop_app.__main__")

    assert len(modules) == len(SHELL_MODULE_NAMES) + 1


def test_importing_shell_modules_constructs_no_analysis_service(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _reimport(monkeypatch)
    application = importlib.import_module("desktop_app.application")
    monkeypatch.setattr(application, "AnalysisService", _ForbiddenService)

    module = importlib.import_module("desktop_app.shell.composition")

    assert module.AnalysisService is _ForbiddenService


def test_importing_shell_modules_constructs_no_export_service(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _reimport(monkeypatch)
    application = importlib.import_module("desktop_app.application")
    monkeypatch.setattr(application, "ExportService", _ForbiddenService)

    module = importlib.import_module("desktop_app.shell.composition")

    assert module.ExportService is _ForbiddenService


def test_importing_shell_modules_performs_no_resource_resolution(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Were resolution done at import, this frozen simulation would raise ``ResourceError``."""

    _simulate_frozen_without_resources(monkeypatch, tmp_path)

    modules = _reimport(monkeypatch, *SHELL_MODULE_NAMES, "desktop_app.__main__")

    for module in modules:
        assert not hasattr(module, "_CONFIG_DIR")
        assert not hasattr(module, "_RESOURCE_ROOT")


def test_importing_the_entry_point_module_does_not_run_main(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _reimport(monkeypatch)
    shell = importlib.import_module("desktop_app.shell")

    def _forbidden_main(*args: Any, **kwargs: Any) -> int:
        raise AssertionError("importing the entry point must not start the application")

    monkeypatch.setattr(shell, "main", _forbidden_main)

    module = importlib.import_module("desktop_app.__main__")

    assert module.main is _forbidden_main


def test_entry_point_module_is_a_thin_guard_only() -> None:
    body = _tree(DESKTOP_APP_DIR / "__main__.py").body
    executable = [
        statement for statement in body if not isinstance(statement, (ast.Import, ast.ImportFrom))
    ]
    docstring, guard = executable

    assert isinstance(docstring, ast.Expr) and isinstance(docstring.value, ast.Constant)
    assert isinstance(guard, ast.If)
    assert isinstance(guard.test, ast.Compare)
    assert isinstance(guard.test.left, ast.Name) and guard.test.left.id == "__name__"
    assert [type(node) for node in guard.body] == [ast.Raise]
    assert guard.orelse == []


# --------------------------------------------------------------------------------------
# Composition
# --------------------------------------------------------------------------------------


def test_startup_constructs_exactly_one_analysis_service(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    analyses: list[Any] = []
    exports: list[Any] = []
    monkeypatch.setattr(composition, "AnalysisService", _spy_service(analyses))
    monkeypatch.setattr(composition, "ExportService", _spy_service(exports))

    code = composition.main(
        root_factory=_root_factory([]), window_factory=_window_factory([])
    )

    assert code == composition.EXIT_OK
    assert len(analyses) == 1


def test_startup_constructs_exactly_one_export_service(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    analyses: list[Any] = []
    exports: list[Any] = []
    monkeypatch.setattr(composition, "AnalysisService", _spy_service(analyses))
    monkeypatch.setattr(composition, "ExportService", _spy_service(exports))

    code = composition.main(
        root_factory=_root_factory([]), window_factory=_window_factory([])
    )

    assert code == composition.EXIT_OK
    assert len(exports) == 1


def test_both_services_are_injected_into_the_same_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    analyses: list[Any] = []
    exports: list[Any] = []
    windows: list[_FakeWindow] = []
    monkeypatch.setattr(composition, "AnalysisService", _spy_service(analyses))
    monkeypatch.setattr(composition, "ExportService", _spy_service(exports))

    composition.main(root_factory=_root_factory([]), window_factory=_window_factory(windows))

    assert len(windows) == 1
    assert windows[0].services.analysis is analyses[0]
    assert windows[0].services.export is exports[0]


def test_the_window_does_not_rebuild_services(monkeypatch: pytest.MonkeyPatch) -> None:
    analyses: list[Any] = []
    exports: list[Any] = []
    monkeypatch.setattr(composition, "AnalysisService", _spy_service(analyses))
    monkeypatch.setattr(composition, "ExportService", _spy_service(exports))

    composition.main(root_factory=_root_factory([]), window_factory=_window_factory([]))

    assert (len(analyses), len(exports)) == (1, 1)
    window_identifiers = _referenced_identifiers(SHELL_DIR / "main_window.py")
    assert "AnalysisService" not in window_identifiers
    assert "ExportService" not in window_identifiers


def test_an_injected_services_factory_replaces_the_composition_root(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _ForbiddenService)
    monkeypatch.setattr(composition, "ExportService", _ForbiddenService)
    supplied = composition.ApplicationServices(analysis=object(), export=object())
    windows: list[_FakeWindow] = []

    code = composition.main(
        services_factory=lambda: supplied,
        root_factory=_root_factory([]),
        window_factory=_window_factory(windows),
    )

    assert code == composition.EXIT_OK
    assert windows[0].services is supplied


def test_the_composition_root_passes_no_config_path_to_the_analysis_service(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """No second resolver: the locator-supplied default (ET-057) is the path exercised."""

    analyses: list[Any] = []
    monkeypatch.setattr(composition, "AnalysisService", _spy_service(analyses))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))

    composition.main(root_factory=_root_factory([]), window_factory=_window_factory([]))

    assert analyses[0].args == ()
    assert analyses[0].kwargs == {}


def test_application_services_is_a_frozen_bundle_of_both_services() -> None:
    services = composition.ApplicationServices(analysis="a", export="e")

    assert (services.analysis, services.export) == ("a", "e")
    with pytest.raises(Exception):
        services.analysis = "other"  # type: ignore[misc]


# --------------------------------------------------------------------------------------
# Startup behaviour
# --------------------------------------------------------------------------------------


def test_successful_startup_creates_one_root_and_one_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))
    roots: list[_FakeRoot] = []
    windows: list[_FakeWindow] = []

    code = composition.main(
        root_factory=_root_factory(roots), window_factory=_window_factory(windows)
    )

    assert code == composition.EXIT_OK
    assert len(roots) == 1
    assert len(windows) == 1
    assert windows[0].root is roots[0]


def test_successful_startup_enters_the_event_loop_exactly_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))
    roots: list[_FakeRoot] = []
    windows: list[_FakeWindow] = []

    composition.main(
        root_factory=_root_factory(roots), window_factory=_window_factory(windows)
    )

    assert windows[0].start_calls == 1
    assert roots[0].mainloop_calls == 1


def test_startup_runs_no_analysis(monkeypatch: pytest.MonkeyPatch) -> None:
    """The spy's ``analyze``/``analyze_file`` raise, so a clean exit is the proof."""

    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))

    code = composition.main(
        root_factory=_root_factory([]), window_factory=_window_factory([])
    )

    assert code == composition.EXIT_OK


def test_startup_writes_no_artifact(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))
    monkeypatch.chdir(tmp_path)

    code = composition.main(
        root_factory=_root_factory([]), window_factory=_window_factory([])
    )

    assert code == composition.EXIT_OK
    assert list(tmp_path.iterdir()) == []


def test_startup_returns_success_after_the_event_loop_returns(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))

    assert composition.main(
        root_factory=_root_factory([]), window_factory=_window_factory([])
    ) == 0


def test_successful_startup_does_not_destroy_the_root(monkeypatch: pytest.MonkeyPatch) -> None:
    """Cleanup is the failure path's job; on success Tk tears itself down when closed."""

    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))
    roots: list[_FakeRoot] = []

    composition.main(root_factory=_root_factory(roots), window_factory=_window_factory([]))

    assert roots[0].destroy_calls == 0


def test_startup_defines_no_command_line_surface(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(composition, "AnalysisService", _spy_service([]))
    monkeypatch.setattr(composition, "ExportService", _spy_service([]))
    windows: list[_FakeWindow] = []

    code = composition.main(
        ["--anything", "--at-all"],
        root_factory=_root_factory([]),
        window_factory=_window_factory(windows),
    )

    assert code == composition.EXIT_OK
    assert len(windows) == 1


# --------------------------------------------------------------------------------------
# The window's own contract, headlessly
# --------------------------------------------------------------------------------------


def test_main_window_sets_the_title_and_keeps_its_injected_services() -> None:
    root = _FakeRoot()
    services = composition.ApplicationServices(analysis="a", export="e")
    built: list[Any] = []

    window = MainWindow(root, services, content_builder=built.append)

    assert root.titles == [WINDOW_TITLE]
    assert window.services is services
    assert built == [root]


def test_main_window_construction_enters_no_event_loop_and_runs_nothing() -> None:
    analyses: list[Any] = []
    root = _FakeRoot()
    services = composition.ApplicationServices(analysis=_spy_service(analyses)(), export=None)

    MainWindow(root, services, content_builder=lambda _root: None)

    assert root.mainloop_calls == 0
    assert root.destroy_calls == 0


def test_main_window_start_enters_the_event_loop_once() -> None:
    root = _FakeRoot()
    window = MainWindow(
        root,
        composition.ApplicationServices(analysis=None, export=None),
        content_builder=lambda _root: None,
    )

    window.start()

    assert root.mainloop_calls == 1


def test_placeholder_text_claims_no_completed_workflow() -> None:
    lowered = PLACEHOLDER_TEXT.lower()

    assert "not implemented" in lowered
    for claim in ("packaged", "release", "installer", "verified", "complete."):
        assert claim not in lowered


# --------------------------------------------------------------------------------------
# Static boundary guards
# --------------------------------------------------------------------------------------


@pytest.mark.parametrize("path", NEW_PRODUCTION_FILES, ids=lambda path: path.name)
@pytest.mark.parametrize(
    "identifier",
    ["ResourceLocator", "parents", "cwd", "getcwd", "_MEIPASS", "frozen", "executable"],
)
def test_new_production_code_holds_no_resource_derivation(path: Path, identifier: str) -> None:
    """Resolution stays in the Locator's single sanctioned point (ADR-0012 D7, ET-057)."""

    assert identifier not in _referenced_identifiers(path)


@pytest.mark.parametrize("path", ALL_DESKTOP_APP_SOURCES, ids=lambda path: path.name)
def test_no_desktop_module_imports_a_prohibited_gui_toolkit(path: Path) -> None:
    prohibited = ("PySide2", "PySide6", "PyQt5", "PyQt6", "wx", "kivy", "customtkinter", "webview")
    imported = _imported_modules(path)

    for module in imported:
        assert module.split(".")[0] not in prohibited


@pytest.mark.parametrize("path", ALL_DESKTOP_APP_SOURCES, ids=lambda path: path.name)
def test_no_desktop_module_imports_war_pro(path: Path) -> None:
    for module in _imported_modules(path):
        assert not module.startswith("war_pro")


@pytest.mark.parametrize("path", ALL_DESKTOP_APP_SOURCES, ids=lambda path: path.name)
def test_no_desktop_module_imports_a_network_or_process_launcher(path: Path) -> None:
    prohibited = (
        "urllib",
        "http",
        "socket",
        "requests",
        "ftplib",
        "smtplib",
        "asyncio",
        "subprocess",
        "webbrowser",
    )
    for module in _imported_modules(path):
        assert module.split(".")[0] not in prohibited


@pytest.mark.parametrize("path", ALL_DESKTOP_APP_SOURCES, ids=lambda path: path.name)
def test_no_desktop_module_launches_an_external_program(path: Path) -> None:
    """No unauthorized external launch anywhere -- with exactly one disclosed exception.

    ADR-0012 D11 (ET-061) authorizes a single, explicit, user-clicked "open output folder"
    action, implemented with ``os.startfile`` in ``main_window.py``'s dedicated
    ``open_output_folder`` function alone (see
    ``tests/test_desktop_app_shell_validation_workflow.py``'s
    ``test_startfile_appears_only_in_main_window_open_output_folder`` for the narrower,
    function-scoped guard). ``Popen``/``system``/``spawnl``/``execv`` remain prohibited
    everywhere, including in ``main_window.py``: only the OS file-explorer association via
    ``startfile`` is authorized, not launching an arbitrary process.
    """

    identifiers = _referenced_identifiers(path)
    allowed_startfile = path.name == "main_window.py"

    for forbidden in ("Popen", "system", "spawnl", "execv"):
        assert forbidden not in identifiers
    if not allowed_startfile:
        assert "startfile" not in identifiers


@pytest.mark.parametrize("path", SHELL_AND_ENTRY_POINT_FILES, ids=lambda path: path.name)
def test_shell_code_imports_no_v1_engine_directly(path: Path) -> None:
    """REQ-12220: sequencing lives behind ``AnalysisService``, not in the presentation layer."""

    engines = ("evidence", "decision", "committee", "reports")
    identifiers = _referenced_identifiers(path)

    for module in _imported_modules(path):
        assert module.split(".")[0] not in engines
    for engine_class in (
        "EvidencePipeline",
        "DecisionEngine",
        "WuzhiReviewCommittee",
        "MorningReportBuilder",
    ):
        assert engine_class not in identifiers


@pytest.mark.parametrize("path", NEW_PRODUCTION_FILES, ids=lambda path: path.name)
def test_no_shell_module_creates_a_root_or_loops_at_import_time(path: Path) -> None:
    called = _module_level_calls(path)

    assert "Tk" not in called
    assert "mainloop" not in called


def test_only_the_window_module_imports_the_gui_toolkit() -> None:
    for path in ALL_DESKTOP_APP_SOURCES:
        imports_tkinter = any(
            module.split(".")[0] == "tkinter" for module in _imported_modules(path)
        )
        assert imports_tkinter == (path.name == "main_window.py")


def test_only_the_et062_authorized_spec_file_exists_and_no_build_or_dist_persists() -> None:
    """ET-062 (ADR-0012 D4/D12) authorizes exactly one onedir `.spec` file at the
    Repository root; `build/`/`dist/` remain transient local verification artifacts that
    must never persist as committed or residual Repository state."""

    assert list(ROOT.glob("*.spec")) == [ROOT / "desktop_app.spec"]
    assert not (ROOT / "build").exists()
    assert not (ROOT / "dist").exists()
    assert list(DESKTOP_APP_DIR.rglob("*.spec")) == []


def test_pyproject_declares_no_gui_or_packaging_dependency() -> None:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")

    for token in (
        "pyinstaller",
        "PyInstaller",
        "PySide",
        "PyQt",
        "wxPython",
        "kivy",
        "[project.scripts]",
        "[gui-scripts]",
        "[build-system]",
    ):
        assert token not in text


def test_the_config_resource_contract_is_untouched() -> None:
    """The Shell adds no resource category and renames none: sanity anchor for ADR-0012 D7."""

    assert CONFIG_DIR_NAME == "config"
    assert (ROOT / CONFIG_DIR_NAME).is_dir()
