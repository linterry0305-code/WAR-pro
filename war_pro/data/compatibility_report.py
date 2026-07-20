from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import Any, Mapping

from war_pro.platform import ValidationError

from .schema_compatibility import CompatibilityResult, assess_backward_compatibility
from .validation import ValidationReport


class CompatibilitySeverity(StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class CompatibilityStatus(StrEnum):
    COMPATIBLE = "compatible"
    COMPATIBLE_WITH_DEPRECATION = "compatible_with_deprecation"
    BREAKING_CHANGE = "breaking_change"


@dataclass(frozen=True, slots=True)
class CompatibilityReport:
    report_version: str
    generation_timestamp: datetime
    target_schema: str
    current_schema_version: str
    compared_schema_version: str | None
    stability: str
    compatibility_result: CompatibilityResult
    classification: CompatibilityStatus
    severity: CompatibilitySeverity
    overall_status: str
    breaking_changes: tuple[str, ...]
    deprecated_elements: tuple[str, ...]
    validation_status: str | None
    validation_snapshot_id: str | None

    def to_dict(self) -> dict[str, object]:
        return {
            "report_version": self.report_version,
            "generation_timestamp": self.generation_timestamp.isoformat(),
            "target_schema": self.target_schema,
            "current_schema_version": self.current_schema_version,
            "compared_schema_version": self.compared_schema_version,
            "stability": self.stability,
            "compatibility_result": {
                "is_backward_compatible": self.compatibility_result.is_backward_compatible,
                "reasons": list(self.compatibility_result.reasons),
            },
            "compatibility_classification": self.classification.value,
            "severity": self.severity.value,
            "overall_status": self.overall_status,
            "breaking_changes_summary": list(self.breaking_changes),
            "deprecated_elements_summary": list(self.deprecated_elements),
            "validation_result": {
                "overall_status": self.validation_status,
                "target_snapshot_id": self.validation_snapshot_id,
            },
        }


class CompatibilityReportGenerator:
    """Presents existing compatibility assessments without changing their rules."""

    def __init__(self, report_version: str = "0.1") -> None:
        self._report_version = report_version

    def generate(
        self,
        previous_schema: Mapping[str, Any],
        current_schema: Mapping[str, Any],
        generation_timestamp: datetime,
        validation_report: ValidationReport | None = None,
    ) -> CompatibilityReport:
        target_schema = self._required_metadata(current_schema, "$id")
        current_version = self._required_metadata(current_schema, "schema_version")
        stability = self._required_metadata(current_schema, "stability")
        comparison = assess_backward_compatibility(previous_schema, current_schema)
        deprecated_elements = self._deprecated_elements(current_schema)

        if not comparison.is_backward_compatible:
            classification = CompatibilityStatus.BREAKING_CHANGE
            severity = CompatibilitySeverity.ERROR
            overall_status = "failed"
        elif deprecated_elements:
            classification = CompatibilityStatus.COMPATIBLE_WITH_DEPRECATION
            severity = CompatibilitySeverity.WARNING
            overall_status = "passed_with_warnings"
        else:
            classification = CompatibilityStatus.COMPATIBLE
            severity = CompatibilitySeverity.INFO
            overall_status = "passed"

        return CompatibilityReport(
            report_version=self._report_version,
            generation_timestamp=generation_timestamp,
            target_schema=target_schema,
            current_schema_version=current_version,
            compared_schema_version=self._optional_metadata(previous_schema, "schema_version"),
            stability=stability,
            compatibility_result=comparison,
            classification=classification,
            severity=severity,
            overall_status=overall_status,
            breaking_changes=comparison.reasons,
            deprecated_elements=deprecated_elements,
            validation_status=(validation_report.overall_status.value if validation_report else None),
            validation_snapshot_id=(validation_report.target_snapshot_id if validation_report else None),
        )

    @staticmethod
    def _required_metadata(schema: Mapping[str, Any], field: str) -> str:
        value = schema.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"schema metadata {field} must be a non-empty string")
        return value

    @staticmethod
    def _optional_metadata(schema: Mapping[str, Any], field: str) -> str | None:
        value = schema.get(field)
        return value if isinstance(value, str) and value.strip() else None

    @staticmethod
    def _deprecated_elements(schema: Mapping[str, Any]) -> tuple[str, ...]:
        deprecated_in = schema.get("deprecated_in")
        if isinstance(deprecated_in, str) and deprecated_in.strip():
            return (f"schema deprecated in {deprecated_in}",)
        return ()
