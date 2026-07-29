"""Runtime-mode-aware, fail-closed resource resolution for the Desktop MVP.

ET-056 / REQ-12213 (and REQ-12211's read-side support). This module is the single place
that answers "where does this packaged resource live right now?" for the Desktop Runtime,
so that no other Desktop module needs its own ``Path(__file__).resolve().parents[N]``
computation — the exact pattern ADR-0012 D7 names as the thing that breaks once the code
runs from a PyInstaller-frozen location.

Supported runtimes:

- **Source checkout** — resolves against the Repository root derived from this module's
  own location.
- **Editable install** — identical to a source checkout: an editable install leaves
  ``desktop_app/`` in the source tree, so the same derivation holds.
- **PyInstaller ``--onedir`` (REQ-12212)** — resolves against ``sys._MEIPASS`` when set,
  otherwise against the executable's directory or its ``_internal`` subdirectory,
  covering both the PyInstaller 5.x (resources beside the exe) and 6.x (resources under
  ``_internal/``) onedir layouts. No ``.spec`` file, build, or binary is produced by this
  module; it only makes such a build resolvable.
- **Future frozen runtimes** — anything that sets ``sys.frozen`` follows the same frozen
  search order; nothing here is specific to onefile vs onedir.

Non-negotiable properties (all covered by ``tests/test_desktop_app_resource_locator.py``):

- **The process's current working directory is never consulted.** ``Path.cwd()`` does not
  appear in this module, and resolution is identical before and after a ``chdir``.
- **Fail-closed.** A missing resource root, a missing directory, a missing file, or an
  incomplete required-config set raises :class:`ResourceError`. Nothing is created,
  defaulted, downloaded, or silently substituted, and a frozen runtime never falls back to
  a source-tree path.
- **No path escape.** Every caller-supplied name is validated (must be relative, must
  contain no ``..`` component) *and* the resolved result must still lie inside the
  category root, which also rejects symlink-based escapes.
- **Read-only.** This module performs existence checks only. It never writes, creates,
  deletes, or mutates anything on disk, and it is not an output-path service: outputs are
  the Export Service's (ET-055) responsibility, and per REQ-12211 they must never land
  inside the packaged resource root — see :meth:`ResourceLocator.is_within_resource_root`,
  which exists so a caller can check that without reimplementing this logic.

Per ADR-0012 D1/D6 and REQ-12202/12203/12204 this module imports no ``war_pro`` module, no
GUI toolkit, and nothing capable of a network call or of launching an external process.
"""

from __future__ import annotations

import sys
from enum import Enum
from pathlib import Path

CONFIG_DIR_NAME = "config"
SCHEMA_DIR_NAME = "schemas"
TEMPLATE_DIR_NAME = "templates"

REQUIRED_CONFIG_FILENAMES = (
    "decision_weights.yaml",
    "evidence_lifetime.yaml",
    "extraction_rules.yaml",
    "source_trust.yaml",
)
"""The four Required-at-runtime config resources named by ADR-0012 D7.

``schemas/`` and ``templates/`` are deliberately *not* in this set: ADR-0012 D7 places them
outside v0.3.0's packaging scope, so a valid frozen build may legitimately ship without
them. They remain resolvable when present (:meth:`ResourceLocator.schema_path`,
:meth:`ResourceLocator.template_path`) and fail closed when absent, rather than being
required at startup.
"""

_SOURCE_BASE_PATH = Path(__file__).resolve().parents[1]


class RuntimeMode(str, Enum):
    """How the Desktop Runtime is executing, for resource-resolution purposes."""

    SOURCE = "source"
    FROZEN = "frozen"


class ResourceError(Exception):
    """Raised when a resource cannot be resolved; never returned as a fallback path.

    Carries the path involved when one is known, mirroring
    :class:`desktop_app.application.export_service.ExportError`'s shape rather than
    inventing a second, parallel error taxonomy.
    """

    def __init__(self, message: str, *, path: Path | None = None) -> None:
        super().__init__(message if path is None else f"{message}: {path}")
        self.path = path


def is_frozen() -> bool:
    """True when running from a frozen build (PyInstaller sets ``sys.frozen``)."""

    return bool(getattr(sys, "frozen", False))


def _frozen_base_candidates() -> list[Path]:
    candidates: list[Path] = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass))
    executable = getattr(sys, "executable", None)
    if executable:
        executable_dir = Path(executable).resolve().parent
        candidates.append(executable_dir)
        candidates.append(executable_dir / "_internal")

    unique: list[Path] = []
    for candidate in candidates:
        resolved = candidate.resolve()
        if resolved not in unique:
            unique.append(resolved)
    return unique


def _resolve_frozen_base_path() -> Path:
    candidates = _frozen_base_candidates()
    for candidate in candidates:
        if (candidate / CONFIG_DIR_NAME).is_dir():
            return candidate
    searched = ", ".join(str(candidate) for candidate in candidates) or "<none>"
    raise ResourceError(
        "Frozen runtime: no packaged resource root containing "
        f"{CONFIG_DIR_NAME}/ was found (searched: {searched})"
    )


class ResourceLocator:
    """Resolves packaged resources for whichever runtime the Desktop App is in.

    ``base_path`` overrides detection entirely and is intended for tests and for a future
    caller that already knows its resource root; it must be an existing directory. It is a
    constructor argument only — there is deliberately no environment-variable override, so
    resource resolution cannot be redirected by ambient process state that no review saw.
    """

    def __init__(self, base_path: Path | None = None) -> None:
        self._mode = RuntimeMode.FROZEN if is_frozen() else RuntimeMode.SOURCE
        if base_path is not None:
            explicit = Path(base_path).resolve()
            if not explicit.is_dir():
                raise ResourceError(
                    "Resource base path is not an existing directory", path=explicit
                )
            self._base_path = explicit
        elif self._mode is RuntimeMode.FROZEN:
            self._base_path = _resolve_frozen_base_path()
        else:
            self._base_path = _SOURCE_BASE_PATH

    @property
    def mode(self) -> RuntimeMode:
        """The detected runtime mode, independent of any explicit ``base_path``."""

        return self._mode

    @property
    def base_path(self) -> Path:
        """The resolved resource root; every resolved resource lies inside it."""

        return self._base_path

    def config_dir(self) -> Path:
        """The config directory, verified to contain all four required config files.

        This is the value to hand to ``AnalysisService(config_dir=...)``: completeness is
        checked here, once, instead of surfacing later as four separate engine-level
        ``ValueError``s at four different points in a run.
        """

        directory = self._require_directory(CONFIG_DIR_NAME)
        missing = [
            filename
            for filename in REQUIRED_CONFIG_FILENAMES
            if not (directory / filename).is_file()
        ]
        if missing:
            raise ResourceError(
                "Required config file(s) missing from resource root: " + ", ".join(missing),
                path=directory,
            )
        return directory

    def config_path(self, filename: str | Path) -> Path:
        """One config file, resolved and verified to exist."""

        return self._require_file(self._require_directory(CONFIG_DIR_NAME), filename)

    def schema_dir(self) -> Path:
        """The schema directory. Raises when the build did not package it (ADR-0012 D7)."""

        return self._require_directory(SCHEMA_DIR_NAME)

    def schema_path(self, relative: str | Path) -> Path:
        """One schema file, e.g. ``"evidence.schema.json"`` or ``"knowledge/x.schema.json"``."""

        return self._require_file(self.schema_dir(), relative)

    def template_dir(self) -> Path:
        """The template directory. Raises when the build did not package it (ADR-0012 D7)."""

        return self._require_directory(TEMPLATE_DIR_NAME)

    def template_path(self, relative: str | Path) -> Path:
        """One template/resource file below ``templates/``."""

        return self._require_file(self.template_dir(), relative)

    def resource_path(self, relative: str | Path) -> Path:
        """Any other packaged file, resolved relative to the resource root itself."""

        return self._require_file(self._base_path, relative)

    def is_within_resource_root(self, path: str | Path) -> bool:
        """True when ``path`` lies inside the packaged resource root.

        Read-only and side-effect-free. Its purpose is REQ-12211: a caller choosing an
        output directory can refuse one that points into packaged-resource space (under a
        frozen build, PyInstaller's extraction path), which is not an output location and
        is not guaranteed to persist. This method decides nothing on the caller's behalf.
        """

        return Path(path).resolve().is_relative_to(self._base_path)

    def _require_directory(self, name: str) -> Path:
        directory = self._resolve_within(self._base_path, name)
        if not directory.is_dir():
            raise ResourceError("Resource directory not found", path=directory)
        return directory

    def _require_file(self, root: Path, relative: str | Path) -> Path:
        path = self._resolve_within(root, relative)
        if not path.is_file():
            raise ResourceError("Resource file not found", path=path)
        return path

    @staticmethod
    def _resolve_within(root: Path, relative: str | Path) -> Path:
        """Validate a caller-supplied name and resolve it inside ``root``, or fail closed.

        Every rejection raises :class:`ResourceError` — one error type for this module, so
        a caller needs exactly one ``except`` clause whether the name was malformed or the
        resource was simply absent.
        """

        if "\x00" in str(relative):
            raise ResourceError("Resource name must not contain a NUL character")

        candidate = Path(relative)
        if not candidate.parts or not str(relative).strip():
            raise ResourceError("Resource name must not be empty")
        if candidate.is_absolute() or candidate.drive or candidate.root:
            raise ResourceError(f"Resource name must be relative, got: {relative}")
        if ".." in candidate.parts:
            raise ResourceError(f"Resource name must not traverse upwards, got: {relative}")

        resolved = (root / candidate).resolve()
        if not resolved.is_relative_to(root.resolve()):
            raise ResourceError(
                f"Resource name escapes its resource root, got: {relative}", path=resolved
            )
        return resolved
