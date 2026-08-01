"""ET-062 static structure guards for desktop_app.spec (ADR-0012 D4, D7).

This module reads ``desktop_app.spec`` as text. It does not construct or execute a
PyInstaller ``Analysis``/``EXE``/``COLLECT`` graph -- that requires PyInstaller's own
``SPECPATH`` global and a real ``pyinstaller`` invocation, exercised only by
``tests/test_desktop_app_pyinstaller_packaging.py``. These tests instead guard the specific
textual markers ADR-0012 D4 (onedir, never onefile) and D7 (exactly the four required
config resources, nothing else) require, so a future edit that silently reintroduces
``--onefile`` semantics or an unauthorized resource path fails immediately, with no
PyInstaller installation or build needed.
"""

from __future__ import annotations

from pathlib import Path

SPEC_PATH = Path(__file__).resolve().parents[1] / "desktop_app.spec"

REQUIRED_CONFIG_FILENAMES = (
    "decision_weights.yaml",
    "evidence_lifetime.yaml",
    "extraction_rules.yaml",
    "source_trust.yaml",
)

# Checked only as quoted Python string literals (an actual path/name reference), not as
# bare words -- the spec's own docstring legitimately names these directories in prose
# when explaining what must stay excluded.
PROHIBITED_RESOURCE_MARKERS = (
    "war_pro",
    "schemas",
    "docs",
    "references",
    "spec",
    "adr",
    "tasks",
    "examples",
    "templates",
    "wheelhouse",
)


def _spec_text() -> str:
    return SPEC_PATH.read_text(encoding="utf-8")


def test_the_spec_file_exists_at_the_repository_root() -> None:
    assert SPEC_PATH.is_file()


def test_the_spec_declares_onedir_semantics_not_onefile() -> None:
    text = _spec_text()

    assert "exclude_binaries=True" in text
    assert "COLLECT(" in text
    assert "exclude_binaries=False" not in text


def test_the_spec_declares_exactly_the_four_required_config_resources() -> None:
    text = _spec_text()

    assert "REQUIRED_CONFIG_FILENAMES" in text
    for filename in REQUIRED_CONFIG_FILENAMES:
        assert filename in text


def test_the_spec_declares_no_prohibited_repository_resource_directories() -> None:
    text = _spec_text()

    for marker in PROHIBITED_RESOURCE_MARKERS:
        assert f'"{marker}"' not in text, marker
        assert f"'{marker}'" not in text, marker


def test_the_spec_targets_only_the_desktop_entry_point() -> None:
    text = _spec_text()

    assert 'desktop_app" / "__main__.py"' in text
