from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Iterable

from .compatibility_report import CompatibilityReport, CompatibilityStatus
from .integrity import IntegrityReport, IntegrityStatus
from .schema_change_classification import SchemaChangeClassificationReport, SchemaChangeType
from .validation import ValidationReport, ValidationStatus


@dataclass(frozen=True, slots=True)
class IntegrityReportSummary:
    summary_version: str
    generation_timestamp: datetime
    latest_check_timestamp: datetime | None
    validation_status_counts: tuple[tuple[ValidationStatus, int], ...]
    compatibility_status_counts: tuple[tuple[CompatibilityStatus, int], ...]
    schema_change_type_counts: tuple[tuple[SchemaChangeType, int], ...]
    integrity_status_counts: tuple[tuple[IntegrityStatus, int], ...]
    integrity_coverage_ratio: float | None
    report_counts: tuple[tuple[str, int], ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "summary_version": self.summary_version,
            "generation_timestamp": self.generation_timestamp.isoformat(),
            "latest_check_timestamp": (
                self.latest_check_timestamp.isoformat() if self.latest_check_timestamp else None
            ),
            "validation_status_counts": self._counts_to_dict(self.validation_status_counts),
            "compatibility_status_counts": self._counts_to_dict(self.compatibility_status_counts),
            "schema_change_type_counts": self._counts_to_dict(self.schema_change_type_counts),
            "integrity_status_counts": self._counts_to_dict(self.integrity_status_counts),
            "integrity_coverage_ratio": self.integrity_coverage_ratio,
            "report_counts": dict(self.report_counts),
        }

    @staticmethod
    def _counts_to_dict(counts: tuple[tuple[object, int], ...]) -> dict[str, int]:
        return {str(status.value): count for status, count in counts}  # type: ignore[attr-defined]


class QueryMetricsGenerator:
    """Builds read-only, deterministic metrics from existing governed results."""

    def __init__(self, summary_version: str = "0.1") -> None:
        self._summary_version = summary_version

    def generate(
        self,
        *,
        generation_timestamp: datetime,
        validation_reports: Iterable[ValidationReport] = (),
        compatibility_reports: Iterable[CompatibilityReport] = (),
        schema_change_reports: Iterable[SchemaChangeClassificationReport] = (),
        integrity_reports: Iterable[IntegrityReport] = (),
    ) -> IntegrityReportSummary:
        validations = tuple(validation_reports)
        compatibilities = tuple(compatibility_reports)
        classifications = tuple(schema_change_reports)
        integrities = tuple(integrity_reports)
        timestamps = (
            *(report.validation_timestamp for report in validations),
            *(report.generation_timestamp for report in compatibilities),
            *(report.generation_timestamp for report in classifications),
        )
        passed_integrity = sum(report.status is IntegrityStatus.PASSED for report in integrities)
        coverage = passed_integrity / len(integrities) if integrities else None

        return IntegrityReportSummary(
            summary_version=self._summary_version,
            generation_timestamp=generation_timestamp,
            latest_check_timestamp=max(timestamps) if timestamps else None,
            validation_status_counts=self._count_enum(
                (report.overall_status for report in validations), ValidationStatus
            ),
            compatibility_status_counts=self._count_enum(
                (report.classification for report in compatibilities), CompatibilityStatus
            ),
            schema_change_type_counts=self._count_enum(
                (change.change_type for report in classifications for change in report.changes),
                SchemaChangeType,
            ),
            integrity_status_counts=self._count_enum(
                (report.status for report in integrities), IntegrityStatus
            ),
            integrity_coverage_ratio=coverage,
            report_counts=(
                ("validation_reports", len(validations)),
                ("compatibility_reports", len(compatibilities)),
                ("schema_change_reports", len(classifications)),
                ("integrity_reports", len(integrities)),
            ),
        )

    @staticmethod
    def _count_enum(values: Iterable[object], enum_type: type) -> tuple[tuple[object, int], ...]:
        totals = {member: 0 for member in enum_type}  # type: ignore[operator]
        for value in values:
            totals[value] += 1
        return tuple((member, totals[member]) for member in enum_type)  # type: ignore[operator]
