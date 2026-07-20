from __future__ import annotations

from datetime import datetime, timedelta, timezone

from war_pro.data import (
    CompatibilityHint,
    CompatibilityReport,
    CompatibilityResult,
    CompatibilitySeverity,
    CompatibilityStatus,
    IntegrityReport,
    IntegrityStatus,
    QueryMetricsGenerator,
    SchemaChange,
    SchemaChangeClassificationReport,
    SchemaChangeType,
    ValidationReport,
    ValidationStatus,
)
from war_pro.data.validation import ValidationStageResult


BASE_TIME = datetime(2026, 7, 19, 11, 0, tzinfo=timezone.utc)


def _validation(status: ValidationStatus, timestamp: datetime) -> ValidationReport:
    return ValidationReport(timestamp, "snapshot", "0.1", (), status, ())


def _compatibility(status: CompatibilityStatus, timestamp: datetime) -> CompatibilityReport:
    compatible = status is not CompatibilityStatus.BREAKING_CHANGE
    return CompatibilityReport(
        "0.1", timestamp, "schema", "0.2", "0.1", "experimental",
        CompatibilityResult(compatible, ()), status, CompatibilitySeverity.INFO,
        "passed", (), (), None, None,
    )


def _classification(timestamp: datetime) -> SchemaChangeClassificationReport:
    change = SchemaChange(
        SchemaChangeType.ADDITION, "/properties/new", None, {"type": "string"},
        CompatibilitySeverity.INFO, CompatibilityHint.COMPATIBLE,
    )
    return SchemaChangeClassificationReport("0.1", timestamp, "schema", "0.1", "0.2", (change,))


def test_summary_aggregates_existing_results_without_recomputation() -> None:
    summary = QueryMetricsGenerator().generate(
        generation_timestamp=BASE_TIME + timedelta(hours=3),
        validation_reports=(
            _validation(ValidationStatus.VALID, BASE_TIME),
            _validation(ValidationStatus.INVALID, BASE_TIME + timedelta(hours=1)),
        ),
        compatibility_reports=(_compatibility(CompatibilityStatus.COMPATIBLE, BASE_TIME + timedelta(hours=2)),),
        schema_change_reports=(_classification(BASE_TIME + timedelta(hours=1)),),
        integrity_reports=(
            IntegrityReport("one", IntegrityStatus.PASSED),
            IntegrityReport("two", IntegrityStatus.MISSING_REFERENCE),
        ),
    )

    assert summary.latest_check_timestamp == BASE_TIME + timedelta(hours=2)
    assert dict(summary.validation_status_counts)[ValidationStatus.VALID] == 1
    assert dict(summary.validation_status_counts)[ValidationStatus.INVALID] == 1
    assert dict(summary.compatibility_status_counts)[CompatibilityStatus.COMPATIBLE] == 1
    assert dict(summary.schema_change_type_counts)[SchemaChangeType.ADDITION] == 1
    assert dict(summary.integrity_status_counts)[IntegrityStatus.PASSED] == 1
    assert summary.integrity_coverage_ratio == 0.5
    assert summary.to_dict()["report_counts"] == {
        "validation_reports": 2,
        "compatibility_reports": 1,
        "schema_change_reports": 1,
        "integrity_reports": 2,
    }


def test_summary_is_deterministic_and_empty_inputs_are_explicit() -> None:
    generator = QueryMetricsGenerator()

    first = generator.generate(generation_timestamp=BASE_TIME)
    second = generator.generate(generation_timestamp=BASE_TIME)

    assert first == second
    assert first.latest_check_timestamp is None
    assert first.integrity_coverage_ratio is None
    assert first.to_dict() == second.to_dict()
    assert all(value == 0 for value in first.to_dict()["validation_status_counts"].values())


def test_summary_contract_is_valid_json_and_declares_et012_metadata() -> None:
    import json
    from pathlib import Path

    schema = json.loads(Path("schemas/data/integrity_report_summary.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/data/integrity-report-summary/0.1"
    assert schema["introduced_in"] == "ET-012"
    assert set(schema["required"]) <= set(schema["properties"])
