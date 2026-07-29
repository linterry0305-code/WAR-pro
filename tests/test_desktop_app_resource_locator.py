from __future__ import annotations

import ast
import sys
from datetime import datetime
from pathlib import Path

import pytest

from desktop_app.application import AnalysisService
from desktop_app.resource_locator import (
    CONFIG_DIR_NAME,
    REQUIRED_CONFIG_FILENAMES,
    SCHEMA_DIR_NAME,
    TEMPLATE_DIR_NAME,
    ResourceError,
    ResourceLocator,
    RuntimeMode,
    is_frozen,
)
from evidence.adapters import JsonFileAdapter

ROOT = Path(__file__).resolve().parents[1]
AS_OF = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
LOCATOR_SOURCE = (ROOT / "desktop_app" / "resource_locator.py").read_text(encoding="utf-8")


def _packaged_layout(base: Path, *, with_schemas: bool = True, with_templates: bool = True) -> Path:
    """Build a synthetic resource root shaped like a packaged onedir build."""

    config_dir = base / CONFIG_DIR_NAME
    config_dir.mkdir(parents=True)
    for filename in REQUIRED_CONFIG_FILENAMES:
        (config_dir / filename).write_text("{}", encoding="utf-8")
    if with_schemas:
        schema_dir = base / SCHEMA_DIR_NAME
        (schema_dir / "knowledge").mkdir(parents=True)
        (schema_dir / "evidence.schema.json").write_text("{}", encoding="utf-8")
        (schema_dir / "knowledge" / "knowledge_record.schema.json").write_text("{}", encoding="utf-8")
    if with_templates:
        template_dir = base / TEMPLATE_DIR_NAME
        template_dir.mkdir(parents=True)
        (template_dir / "morning_report.md.tmpl").write_text("# {{title}}\n", encoding="utf-8")
    return base


def _freeze(monkeypatch: pytest.MonkeyPatch, *, meipass: Path | None, executable: Path) -> None:
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    if meipass is None:
        monkeypatch.delattr(sys, "_MEIPASS", raising=False)
    else:
        monkeypatch.setattr(sys, "_MEIPASS", str(meipass), raising=False)
    monkeypatch.setattr(sys, "executable", str(executable), raising=False)


# --- source checkout / editable install -------------------------------------------------

def test_source_checkout_resolves_to_repository_root() -> None:
    locator = ResourceLocator()

    assert locator.mode is RuntimeMode.SOURCE
    assert is_frozen() is False
    assert locator.base_path == ROOT


def test_config_dir_resolves_and_is_complete_in_source_checkout() -> None:
    config_dir = ResourceLocator().config_dir()

    assert config_dir == ROOT / CONFIG_DIR_NAME
    assert config_dir.is_dir()


@pytest.mark.parametrize("filename", REQUIRED_CONFIG_FILENAMES)
def test_every_required_config_file_resolves_in_source_checkout(filename: str) -> None:
    path = ResourceLocator().config_path(filename)

    assert path == ROOT / CONFIG_DIR_NAME / filename
    assert path.is_file()


def test_resolution_does_not_depend_on_current_working_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    before = ResourceLocator().config_dir()
    monkeypatch.chdir(tmp_path)

    after = ResourceLocator().config_dir()

    assert after == before == ROOT / CONFIG_DIR_NAME
    assert not (tmp_path / CONFIG_DIR_NAME).exists()


def test_resource_locator_code_never_reads_the_process_working_directory() -> None:
    # Executable behaviour, not prose: the module's docstring is allowed to *mention*
    # Path.cwd() while promising not to call it (EDS-RUNTIME-001), so this parses the AST
    # rather than grepping text.
    tree = ast.parse(LOCATOR_SOURCE)
    attributes = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}

    assert "cwd" not in attributes
    assert "getcwd" not in attributes | names
    assert "chdir" not in attributes | names


def test_explicit_base_path_overrides_detection(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    locator = ResourceLocator(base)

    assert locator.base_path == base.resolve()
    assert locator.config_dir() == (base / CONFIG_DIR_NAME).resolve()


def test_explicit_base_path_must_be_an_existing_directory(tmp_path: Path) -> None:
    with pytest.raises(ResourceError):
        ResourceLocator(tmp_path / "does_not_exist")

    a_file = tmp_path / "a_file"
    a_file.write_text("x", encoding="utf-8")
    with pytest.raises(ResourceError):
        ResourceLocator(a_file)


# --- fail-closed behaviour --------------------------------------------------------------

def test_missing_config_directory_fails_closed(tmp_path: Path) -> None:
    locator = ResourceLocator(tmp_path)

    with pytest.raises(ResourceError, match="Resource directory not found"):
        locator.config_dir()


def test_incomplete_config_set_fails_closed_and_names_the_missing_file(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    (base / CONFIG_DIR_NAME / "source_trust.yaml").unlink()

    with pytest.raises(ResourceError, match="source_trust.yaml"):
        ResourceLocator(base).config_dir()


def test_unknown_config_file_fails_closed(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    with pytest.raises(ResourceError, match="Resource file not found"):
        ResourceLocator(base).config_path("not_a_config.yaml")


def test_missing_resource_never_returns_a_nonexistent_path(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    locator = ResourceLocator(base)

    for call in (
        lambda: locator.config_path("absent.yaml"),
        lambda: locator.schema_path("absent.schema.json"),
        lambda: locator.template_path("absent.tmpl"),
        lambda: locator.resource_path("absent.txt"),
    ):
        with pytest.raises(ResourceError):
            call()


# --- path validation --------------------------------------------------------------------

@pytest.mark.parametrize(
    "name",
    [
        "../pyproject.toml",
        "../../etc/passwd",
        "knowledge/../../pyproject.toml",
        "..",
    ],
)
def test_upward_traversal_is_rejected(tmp_path: Path, name: str) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    with pytest.raises(ResourceError, match="traverse upwards"):
        ResourceLocator(base).config_path(name)


def test_absolute_path_is_rejected(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    absolute = base / CONFIG_DIR_NAME / "source_trust.yaml"

    with pytest.raises(ResourceError, match="must be relative"):
        ResourceLocator(base).config_path(absolute)


@pytest.mark.parametrize("name", ["", "   ", "\t"])
def test_empty_name_is_rejected(tmp_path: Path, name: str) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    with pytest.raises(ResourceError, match="must not be empty"):
        ResourceLocator(base).config_path(name)


def test_nul_character_in_name_is_rejected(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    with pytest.raises(ResourceError, match="NUL"):
        ResourceLocator(base).config_path("source_trust\x00.yaml")


def test_symlink_escaping_the_resource_root_is_rejected(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    outside = tmp_path / "outside.yaml"
    outside.write_text("{}", encoding="utf-8")
    link = base / CONFIG_DIR_NAME / "escape.yaml"
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError):
        pytest.skip("symlink creation not permitted in this environment")

    with pytest.raises(ResourceError, match="escapes its resource root"):
        ResourceLocator(base).config_path("escape.yaml")


def test_every_resolved_path_stays_inside_the_resource_root(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    locator = ResourceLocator(base)

    resolved = [
        locator.config_dir(),
        locator.config_path("source_trust.yaml"),
        locator.schema_dir(),
        locator.schema_path("knowledge/knowledge_record.schema.json"),
        locator.template_dir(),
        locator.template_path("morning_report.md.tmpl"),
    ]

    assert all(path.is_relative_to(locator.base_path) for path in resolved)
    assert all(locator.is_within_resource_root(path) for path in resolved)


# --- schema and template/resource resolution -------------------------------------------

def test_schema_paths_resolve_in_source_checkout() -> None:
    locator = ResourceLocator()

    assert locator.schema_dir() == ROOT / SCHEMA_DIR_NAME
    assert locator.schema_path("evidence.schema.json").is_file()
    assert locator.schema_path("knowledge/knowledge_record.schema.json").is_file()


def test_schema_directory_absent_fails_closed_not_silently(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged", with_schemas=False)
    locator = ResourceLocator(base)

    with pytest.raises(ResourceError, match="Resource directory not found"):
        locator.schema_dir()
    with pytest.raises(ResourceError, match="Resource directory not found"):
        locator.schema_path("evidence.schema.json")
    # ADR-0012 D7: schemas are outside v0.3.0 packaging scope, so config must still work.
    assert locator.config_dir().is_dir()


def test_template_paths_resolve_from_a_packaged_layout(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    locator = ResourceLocator(base)

    assert locator.template_dir() == (base / TEMPLATE_DIR_NAME).resolve()
    assert locator.template_path("morning_report.md.tmpl").read_text(encoding="utf-8").startswith("#")


def test_template_directory_absent_fails_closed(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged", with_templates=False)

    with pytest.raises(ResourceError, match="Resource directory not found"):
        ResourceLocator(base).template_dir()


def test_generic_resource_path_resolves_relative_to_the_root(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    (base / "README.md").write_text("packaged", encoding="utf-8")
    locator = ResourceLocator(base)

    assert locator.resource_path("README.md") == (base / "README.md").resolve()
    assert locator.resource_path(f"{CONFIG_DIR_NAME}/source_trust.yaml").is_file()


# --- frozen (PyInstaller onedir) runtime -------------------------------------------------

def test_frozen_runtime_resolves_against_meipass(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    meipass = _packaged_layout(tmp_path / "meipass")
    _freeze(monkeypatch, meipass=meipass, executable=tmp_path / "dist" / "WAR Pro.exe")

    locator = ResourceLocator()

    assert locator.mode is RuntimeMode.FROZEN
    assert is_frozen() is True
    assert locator.base_path == meipass.resolve()
    assert locator.config_dir() == (meipass / CONFIG_DIR_NAME).resolve()


def test_frozen_onedir_falls_back_to_the_executable_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    dist = _packaged_layout(tmp_path / "dist")
    executable = dist / "WAR Pro.exe"
    executable.write_bytes(b"")
    _freeze(monkeypatch, meipass=None, executable=executable)

    locator = ResourceLocator()

    assert locator.base_path == dist.resolve()
    assert locator.config_path("decision_weights.yaml").is_file()


def test_frozen_onedir_falls_back_to_the_internal_subdirectory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    dist = tmp_path / "dist"
    internal = _packaged_layout(dist / "_internal")
    executable = dist / "WAR Pro.exe"
    executable.write_bytes(b"")
    _freeze(monkeypatch, meipass=None, executable=executable)

    locator = ResourceLocator()

    assert locator.base_path == internal.resolve()
    assert locator.config_dir() == (internal / CONFIG_DIR_NAME).resolve()


def test_frozen_runtime_without_packaged_resources_fails_closed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    _freeze(monkeypatch, meipass=empty, executable=empty / "WAR Pro.exe")

    with pytest.raises(ResourceError, match="no packaged resource root"):
        ResourceLocator()


def test_frozen_runtime_never_falls_back_to_the_source_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    _freeze(monkeypatch, meipass=empty, executable=empty / "WAR Pro.exe")

    with pytest.raises(ResourceError) as excinfo:
        ResourceLocator()

    assert str(ROOT) not in str(excinfo.value)


def test_frozen_meipass_wins_over_the_executable_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    meipass = _packaged_layout(tmp_path / "meipass")
    dist = _packaged_layout(tmp_path / "dist")
    _freeze(monkeypatch, meipass=meipass, executable=dist / "WAR Pro.exe")

    assert ResourceLocator().base_path == meipass.resolve()


def test_packaged_resource_root_is_identifiable_as_a_non_output_location(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ-12211 support: a caller can tell packaged-resource space from a real output dir."""

    meipass = _packaged_layout(tmp_path / "meipass")
    _freeze(monkeypatch, meipass=meipass, executable=tmp_path / "dist" / "WAR Pro.exe")
    locator = ResourceLocator()
    user_output_dir = tmp_path / "user_documents" / "war_pro_output"

    assert locator.is_within_resource_root(meipass) is True
    assert locator.is_within_resource_root(meipass / CONFIG_DIR_NAME / "nested" / "out.json") is True
    assert locator.is_within_resource_root(user_output_dir) is False


# --- purity / boundary checks ------------------------------------------------------------

def test_resolution_is_read_only_and_creates_nothing(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")
    before = sorted(path.relative_to(base) for path in base.rglob("*"))
    locator = ResourceLocator(base)

    locator.config_dir()
    locator.schema_dir()
    locator.template_path("morning_report.md.tmpl")
    with pytest.raises(ResourceError):
        locator.config_path("absent.yaml")
    with pytest.raises(ResourceError):
        locator.template_path("absent.tmpl")

    assert sorted(path.relative_to(base) for path in base.rglob("*")) == before


def test_repeated_locators_and_calls_are_consistent(tmp_path: Path) -> None:
    base = _packaged_layout(tmp_path / "packaged")

    first = ResourceLocator(base)
    second = ResourceLocator(base)

    assert first.base_path == second.base_path
    assert first.config_dir() == second.config_dir() == first.config_dir()


def test_resource_locator_imports_only_the_standard_library_it_declares() -> None:
    imported_roots: set[str] = set()
    for node in ast.walk(ast.parse(LOCATOR_SOURCE)):
        if isinstance(node, ast.Import):
            imported_roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_roots.add(node.module.split(".")[0])

    assert imported_roots == {"__future__", "sys", "enum", "pathlib"}


def test_resource_locator_source_contains_no_forbidden_imports() -> None:
    source = LOCATOR_SOURCE
    forbidden = (
        "import requests",
        "import urllib",
        "import socket",
        "import http.client",
        "import subprocess",
        "import webbrowser",
        "import tkinter",
        "import war_pro",
        "from war_pro",
        "os.startfile",
        "import PyInstaller",
    )
    for token in forbidden:
        assert token not in source, f"forbidden token {token!r} found in resource_locator.py"


def test_importing_resource_locator_pulls_in_no_gui_network_or_packaging_modules() -> None:
    import importlib

    for name in list(sys.modules):
        if name == "desktop_app" or name.startswith("desktop_app."):
            del sys.modules[name]

    before = set(sys.modules)
    importlib.import_module("desktop_app.resource_locator")
    newly_imported = set(sys.modules) - before

    forbidden_roots = {
        "tkinter",
        "PyInstaller",
        "requests",
        "urllib",
        "socket",
        "http",
        "subprocess",
        "webbrowser",
        "war_pro",
    }
    offending = {name for name in newly_imported if name.split(".")[0] in forbidden_roots}
    assert offending == set()


# --- real integration with the untouched ET-054 service ----------------------------------

def test_located_config_dir_drives_a_real_analysis_run() -> None:
    locator = ResourceLocator()
    service = AnalysisService(config_dir=locator.config_dir())
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")

    result = service.analyze(records, AS_OF)

    assert result.evidence_set["asset"]["symbol"] == "2330"
    assert len(result.committee_report["members"]) == 5
    assert "# WUZHI AI Radar Pro" in result.morning_report_markdown
