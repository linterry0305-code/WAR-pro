"""GUI-agnostic orchestration of the existing V1 pipeline (ET-054, REQ-12220).

This module is the single call site that sequences Evidence -> Decision -> Committee ->
Report end to end. It reuses ``EvidencePipeline``, ``DecisionEngine``,
``WuzhiReviewCommittee``, and ``MorningReportBuilder`` exactly as they exist today; it
adds no scoring, validation, or decision rule of its own (REQ-12219), and it performs no
file output (the Export Service, not yet built, owns writing artifacts to disk).

Per ADR-0012 / RCR-007, this module must not import ``war_pro`` (REQ-12202/12203) and
must perform no network access (REQ-12204).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Callable, TypeVar

from committee import WuzhiReviewCommittee
from decision import DecisionEngine
from desktop_app.resource_locator import ResourceLocator
from evidence import EvidencePipeline
from evidence.adapters import JsonFileAdapter
from evidence.models import RawRecord
from reports import MorningReportBuilder

_DEFAULT_DECISION_CONFIG_NAME = "decision_weights.yaml"

_T = TypeVar("_T")


class AnalysisStage(str, Enum):
    """The four mandatory, ordered stages of the V1 pipeline."""

    EVIDENCE = "evidence"
    DECISION = "decision"
    COMMITTEE = "committee"
    REPORT = "report"


ProgressCallback = Callable[[AnalysisStage], None]
"""Called immediately before each stage starts. GUI-agnostic: takes only an
``AnalysisStage`` value, never a GUI widget, thread, or event-loop object."""


class AnalysisError(Exception):
    """Raised when one pipeline stage fails; halts the run without a partial result.

    The triggering exception (always a ``ValueError`` or ``OSError`` raised by the
    underlying engine's own fail-closed validation) is preserved via Python exception
    chaining (``raise ... from exc``) and remains available as ``__cause__``. This class
    adds a stage marker; it does not replace, swallow, or reinterpret the original error.
    """

    def __init__(self, stage: AnalysisStage, message: str) -> None:
        super().__init__(f"{stage.value} stage failed: {message}")
        self.stage = stage


@dataclass(frozen=True)
class AnalysisResult:
    """Immutable snapshot of one successful, complete four-stage run.

    Every field is the plain-dict (or, for the report, plain-string) contract already
    produced and validated by the corresponding V1 engine's own ``to_dict()`` /
    ``build()``. This service does not reshape or add fields to any of them.
    """

    evidence_set: dict[str, Any]
    decision_brief: dict[str, Any]
    committee_report: dict[str, Any]
    morning_report_markdown: str


class AnalysisService:
    """The single orchestration entry point for the Desktop MVP (REQ-12220).

    Construction loads the same configuration files the existing CLI scripts load
    (``config/*.yaml``, JSON-formatted); no argument here depends on ``argparse``,
    ``sys.argv``, the process's current working directory, or any CLI concept, and this
    class never calls ``print`` or ``sys.exit``.

    When no ``config_dir`` is given the directory is resolved by
    :class:`desktop_app.resource_locator.ResourceLocator`, which works in a source
    checkout and under a PyInstaller-frozen build alike (ADR-0012 D7, REQ-12213). That
    resolution happens here, per instance, never at module import time, and it fails
    closed: a :class:`~desktop_app.resource_locator.ResourceError` propagates rather than
    falling back to a source-tree or working-directory guess.
    """

    def __init__(
        self,
        config_dir: Path | None = None,
        decision_config_path: Path | None = None,
    ) -> None:
        # Only resolve when the caller supplied nothing: an explicit config_dir must never
        # construct a ResourceLocator or read frozen-runtime state.
        if config_dir is None:
            config_dir = ResourceLocator().config_dir()
        decision_config_path = (
            decision_config_path
            if decision_config_path is not None
            else config_dir / _DEFAULT_DECISION_CONFIG_NAME
        )
        self._evidence_pipeline = EvidencePipeline(config_dir)
        self._decision_engine = DecisionEngine(decision_config_path)
        self._committee = WuzhiReviewCommittee()
        self._report_builder = MorningReportBuilder()

    def analyze_file(
        self,
        raw_records_path: Path,
        as_of: datetime,
        *,
        on_stage: ProgressCallback | None = None,
    ) -> AnalysisResult:
        """Load Raw Records JSON from ``raw_records_path`` and run the full pipeline.

        Loading itself is not a pipeline stage: a malformed input file raises
        ``ValueError`` directly from ``JsonFileAdapter.load`` (unchanged, not wrapped in
        ``AnalysisError``), since no stage has started yet.
        """

        records = JsonFileAdapter().load(raw_records_path)
        return self.analyze(records, as_of, on_stage=on_stage)

    def analyze(
        self,
        records: list[RawRecord],
        as_of: datetime,
        *,
        on_stage: ProgressCallback | None = None,
    ) -> AnalysisResult:
        """Run Evidence -> Decision -> Committee -> Report and return one result.

        There is no supported way to start from Decision, Committee, or Report alone, and
        no way to run a partial sequence: every call executes all four stages. If any
        stage raises, this method stops immediately at that stage and raises
        ``AnalysisError`` chained to the original exception; it never returns a result for
        a run that did not complete every stage.

        ``records`` is not mutated: every V1 record/evidence dataclass involved is either
        frozen (``RawRecord``) or is only read via ``.to_dict()`` snapshots passed forward
        as new plain dicts.
        """

        evidence_set = self._run_stage(
            AnalysisStage.EVIDENCE, on_stage, self._evidence_pipeline.run, records, as_of
        ).to_dict()
        decision_brief = self._run_stage(
            AnalysisStage.DECISION, on_stage, self._decision_engine.evaluate, evidence_set
        ).to_dict()
        committee_report = self._run_stage(
            AnalysisStage.COMMITTEE,
            on_stage,
            self._committee.review,
            decision_brief,
            evidence_set,
        ).to_dict()
        morning_report = self._run_stage(
            AnalysisStage.REPORT,
            on_stage,
            self._report_builder.build,
            evidence_set,
            decision_brief,
            committee_report,
        )
        return AnalysisResult(evidence_set, decision_brief, committee_report, morning_report)

    @staticmethod
    def _run_stage(
        stage: AnalysisStage,
        on_stage: ProgressCallback | None,
        func: Callable[..., _T],
        *args: Any,
    ) -> _T:
        if on_stage is not None:
            on_stage(stage)
        try:
            return func(*args)
        except (ValueError, OSError) as exc:
            raise AnalysisError(stage, str(exc)) from exc
