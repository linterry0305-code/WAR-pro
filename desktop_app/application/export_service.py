"""GUI-agnostic, fail-closed artifact writer for the Desktop MVP (ET-055, REQ-12209..12211).

This module owns exactly one responsibility: writing the four artifacts already produced
by :class:`desktop_app.application.analysis_service.AnalysisResult` to a user-selected
output directory. It does not run any pipeline stage, recompute any score/posture/stance,
or validate business content — that already happened inside the engines that produced
``AnalysisResult`` (see ``analysis_service.py``).
"""

from __future__ import annotations

import json
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path

from desktop_app.application.analysis_service import AnalysisResult

EVIDENCE_FILENAME = "evidence_set.json"
DECISION_FILENAME = "decision_brief.json"
COMMITTEE_FILENAME = "committee_report.json"
MORNING_REPORT_FILENAME = "morning_report.md"
"""Fixed, stable, locale-independent output filenames.

No asset symbol, UUID, timestamp, or username is embedded: the output directory itself
is the thing that varies per run (the user picks it), not the filenames inside it. This
keeps the contract predictable and trivially testable.
"""


class ExportError(Exception):
    """Raised when export cannot complete; never raised after files were fully written.

    Wraps the triggering ``OSError``/``TypeError``/``ValueError`` via exception chaining
    (``raise ... from exc``); it does not invent a parallel error-code system and does not
    hide which path was involved when one is known.
    """

    def __init__(self, message: str, *, path: Path | None = None) -> None:
        super().__init__(message if path is None else f"{message}: {path}")
        self.path = path


@dataclass(frozen=True)
class ExportResult:
    """Returned only when all four artifacts were written successfully.

    There is no "partial" variant: a run that did not finish writing every file raises
    :class:`ExportError` instead of constructing this object.
    """

    output_directory: Path
    evidence_path: Path
    decision_path: Path
    committee_path: Path
    morning_report_path: Path

    @property
    def written_file_count(self) -> int:
        return 4


class ExportService:
    """Writes one :class:`AnalysisResult` to disk as four fixed-name artifacts.

    Design notes (see ET-055 Execution Record for the full rationale):

    - **Overwrite protection is fail-closed and all-or-nothing.** With ``overwrite=False``
      (the default), if *any* of the four target files already exists, the export is
      refused before anything is written — never a subset.
    - **Staged temporary-write strategy, not four-file transactional atomicity.** Every
      artifact is first fully serialized and written to a temporary file in the same
      directory (fsynced), and only once *all four* temporary writes succeed does the
      service rename them into place with ``os.replace`` (atomic on both POSIX and
      Windows for same-volume renames). Each individual file's replacement is atomic; the
      four-file *sequence* of replacements is not itself one atomic transaction — a
      failure between the first and last rename (e.g. the directory becoming
      unwritable mid-sequence) can leave some but not all targets replaced. This
      class does not claim otherwise. What it does guarantee: a failure during
      *serialization or temp-file writing* touches zero real target files, and any
      temporary file is always cleaned up, on any exception, in every code path.
    """

    def export(
        self,
        result: AnalysisResult,
        output_directory: Path,
        *,
        overwrite: bool = False,
    ) -> ExportResult:
        output_directory = Path(output_directory).resolve()
        self._prepare_output_directory(output_directory)

        targets = (
            (output_directory / EVIDENCE_FILENAME, self._json_bytes(result.evidence_set)),
            (output_directory / DECISION_FILENAME, self._json_bytes(result.decision_brief)),
            (output_directory / COMMITTEE_FILENAME, self._json_bytes(result.committee_report)),
            (output_directory / MORNING_REPORT_FILENAME, result.morning_report_markdown.encode("utf-8")),
        )

        if not overwrite:
            conflicts = [path for path, _ in targets if path.exists()]
            if conflicts:
                raise ExportError(
                    "Refusing to overwrite existing file(s) with overwrite=False: "
                    + ", ".join(str(path) for path in conflicts)
                )

        temp_paths: list[Path] = []
        try:
            for path, payload in targets:
                temp_paths.append(self._write_temp(path, payload))
            for temp_path, (path, _payload) in zip(temp_paths, targets):
                os.replace(temp_path, path)
        except OSError as exc:
            failing_path = Path(exc.filename) if exc.filename else None
            raise ExportError("Failed writing export artifact", path=failing_path) from exc
        finally:
            for temp_path in temp_paths:
                temp_path.unlink(missing_ok=True)

        evidence_path, decision_path, committee_path, morning_report_path = (
            path for path, _payload in targets
        )
        return ExportResult(
            output_directory=output_directory,
            evidence_path=evidence_path,
            decision_path=decision_path,
            committee_path=committee_path,
            morning_report_path=morning_report_path,
        )

    @staticmethod
    def _prepare_output_directory(output_directory: Path) -> None:
        try:
            output_directory.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise ExportError("Cannot create output directory", path=output_directory) from exc
        if not output_directory.is_dir():
            raise ExportError("Output path exists and is not a directory", path=output_directory)

    @staticmethod
    def _json_bytes(payload: dict) -> bytes:
        try:
            text = json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ExportError("Result payload is not JSON-serializable") from exc
        return text.encode("utf-8")

    @staticmethod
    def _write_temp(path: Path, payload: bytes) -> Path:
        fd, raw_tmp_name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent)
        )
        tmp_path = Path(raw_tmp_name)
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(payload)
                handle.flush()
                os.fsync(handle.fileno())
        except BaseException:
            tmp_path.unlink(missing_ok=True)
            raise
        return tmp_path
