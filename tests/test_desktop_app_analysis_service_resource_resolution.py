"""ET-057 integration seam: AnalysisService's default config directory comes from the
Resource Locator (ADR-0012 D7, REQ-12213).

These tests exercise the seam only. The Locator's own candidate ordering, path validation,
and containment rules are covered by ``tests/test_desktop_app_resource_locator.py`` and are
deliberately not restated here.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

import pytest

from desktop_app.application import AnalysisError, AnalysisService
from desktop_app.application import analysis_service as analysis_service_module
from desktop_app.resource_locator import (
    CONFIG_DIR_NAME,
    REQUIRED_CONFIG_FILENAMES,
    ResourceError,
    ResourceLocator,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_CONFIG_DIR = ROOT / CONFIG_DIR_NAME
DECISION_CONFIG_NAME = "decision_weights.yaml"
SOURCE_TRUST_CONFIG_NAME = "source_trust.yaml"
MARKER_KEY = "_et057_resolution_marker"

ANALYSIS_SERVICE_SOURCE = (
    ROOT / "desktop_app" / "application" / "analysis_service.py"
).read_text(encoding="utf-8")


def _make_resource_root(base: Path, marker: str) -> Path:
    """A complete resource root whose config is distinguishable from the source tree.

    Every required file is copied verbatim so the real engines still load, then a marker is
    injected into two of them. A test that reads the marker back off a constructed engine is
    proving the resolved directory actually fed the pipeline, not merely that a call happened.
    """

    config_dir = base / CONFIG_DIR_NAME
    config_dir.mkdir(parents=True)
    for filename in REQUIRED_CONFIG_FILENAMES:
        config_dir.joinpath(filename).write_text(
            SOURCE_CONFIG_DIR.joinpath(filename).read_text(encoding="utf-8"), encoding="utf-8"
        )
    for filename in (DECISION_CONFIG_NAME, SOURCE_TRUST_CONFIG_NAME):
        target = config_dir / filename
        payload = json.loads(target.read_text(encoding="utf-8"))
        payload[MARKER_KEY] = marker
        target.write_text(json.dumps(payload), encoding="utf-8")
    return base


def _simulate_frozen(monkeypatch: pytest.MonkeyPatch, neutral: Path, meipass: Path | None) -> None:
    """Put the process in the Locator's frozen mode without building anything.

    ``sys.executable`` is redirected to a directory holding no ``config/`` so the executable
    and ``_internal/`` candidates cannot accidentally qualify and mask the assertion.
    """

    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(neutral / "no_resources" / "app.exe"))
    if meipass is None:
        monkeypatch.delattr(sys, "_MEIPASS", raising=False)
    else:
        monkeypatch.setattr(sys, "_MEIPASS", str(meipass), raising=False)


def test_source_config_carries_no_marker() -> None:
    """Guards every marker assertion below: a source-tree fallback can never fake a match."""

    source_decision = json.loads(
        (SOURCE_CONFIG_DIR / DECISION_CONFIG_NAME).read_text(encoding="utf-8")
    )
    assert MARKER_KEY not in source_decision


def test_default_config_dir_is_supplied_by_the_resource_locator(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = _make_resource_root(tmp_path / "locator_root", "from-locator")
    constructed: list[Path] = []

    class _SpyLocator(ResourceLocator):
        def __init__(self, base_path: Path | None = None) -> None:
            super().__init__(base)
            constructed.append(self.base_path)

    monkeypatch.setattr(analysis_service_module, "ResourceLocator", _SpyLocator)

    service = AnalysisService()

    assert constructed == [base.resolve()]
    assert service._decision_engine.config[MARKER_KEY] == "from-locator"
    assert service._evidence_pipeline.source_scores[MARKER_KEY] == "from-locator"


def test_explicit_config_dir_never_constructs_a_resource_locator(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = _make_resource_root(tmp_path / "explicit_root", "from-caller")

    class _ForbiddenLocator:
        def __init__(self, *args: object, **kwargs: object) -> None:
            raise AssertionError("ResourceLocator must not be constructed when config_dir is given")

    monkeypatch.setattr(analysis_service_module, "ResourceLocator", _ForbiddenLocator)

    service = AnalysisService(config_dir=base / CONFIG_DIR_NAME)

    assert service._decision_engine.config[MARKER_KEY] == "from-caller"


def test_explicit_config_dir_still_wins_in_a_simulated_frozen_runtime(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = _make_resource_root(tmp_path / "explicit_root", "from-caller-frozen")
    _simulate_frozen(monkeypatch, tmp_path, meipass=None)

    service = AnalysisService(config_dir=base / CONFIG_DIR_NAME)

    assert service._decision_engine.config[MARKER_KEY] == "from-caller-frozen"


def test_source_layout_default_resolves_the_repository_config_regardless_of_cwd(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected = json.loads((SOURCE_CONFIG_DIR / DECISION_CONFIG_NAME).read_text(encoding="utf-8"))
    monkeypatch.chdir(tmp_path)

    service = AnalysisService()

    assert service._decision_engine.config == expected


def test_frozen_runtime_default_resolves_the_packaged_resource_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = _make_resource_root(tmp_path / "frozen_root", "from-frozen-root")
    _simulate_frozen(monkeypatch, tmp_path, meipass=base)

    service = AnalysisService()

    assert service._decision_engine.config[MARKER_KEY] == "from-frozen-root"
    assert service._evidence_pipeline.source_scores[MARKER_KEY] == "from-frozen-root"


def test_frozen_runtime_without_a_resource_root_fails_closed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _simulate_frozen(monkeypatch, tmp_path, meipass=None)

    with pytest.raises(ResourceError) as excinfo:
        AnalysisService()

    assert not isinstance(excinfo.value, AnalysisError)
    assert str(ROOT) not in str(excinfo.value)


def test_incomplete_required_config_fails_closed_and_names_the_missing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    base = _make_resource_root(tmp_path / "incomplete_root", "unused")
    (base / CONFIG_DIR_NAME / SOURCE_TRUST_CONFIG_NAME).unlink()
    _simulate_frozen(monkeypatch, tmp_path, meipass=base)

    with pytest.raises(ResourceError) as excinfo:
        AnalysisService()

    assert SOURCE_TRUST_CONFIG_NAME in str(excinfo.value)


def test_importing_the_module_performs_no_resource_resolution(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Import must stay inert: were resolution at module level, this frozen simulation with
    no resource root would raise ``ResourceError`` during the import below."""

    _simulate_frozen(monkeypatch, tmp_path, meipass=None)
    for name in list(sys.modules):
        if name == "desktop_app" or name.startswith("desktop_app."):
            del sys.modules[name]

    module = importlib.import_module("desktop_app.application.analysis_service")

    assert not hasattr(module, "_REPO_ROOT")
    assert not hasattr(module, "_DEFAULT_CONFIG_DIR")


@pytest.mark.parametrize(
    "token",
    ["parents[", "_REPO_ROOT", "_DEFAULT_CONFIG_DIR", "getcwd", "Path.cwd", "_MEIPASS", "sys.frozen"],
)
def test_analysis_service_source_holds_no_path_derivation_of_its_own(token: str) -> None:
    """Frozen detection and root derivation belong to the Locator alone; a second copy here
    is the drift ADR-0012 D7 forbids."""

    assert token not in ANALYSIS_SERVICE_SOURCE
