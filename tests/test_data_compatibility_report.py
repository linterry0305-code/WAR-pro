from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

import pytest

from war_pro.data import (
    CompatibilityReportGenerator,
    CompatibilitySeverity,
    CompatibilityStatus,
    DataValidationPipeline,
    InMemoryDataCatalog,
    SourceDefinition,
    SourceSnapshot,
    ValidationStatus,
)
from war_pro.platform import ValidationError


REPORT_TIME = datetime(2026, 7, 19, 9, 0, tzinfo=timezone.utc)
SCHEMA_DIRECTORY = Path("schemas/data")


def _schema(name: str = "data_record.schema.json") -> dict[str, object]:
    return json.loads((SCHEMA_DIRECTORY / name).read_text(encoding="utf-8"))


def _validation_report():
    payload = b"snapshot-content"
    catalog = InMemoryDataCatalog()
    catalog.add_source(SourceDefinition("twse", "TWSE", 100, "public", "terms"))
    catalog.add_snapshot(
        SourceSnapshot(
            "snapshot-001",
            "twse",
            datetime(2026, 7, 19, tzinfo=timezone.utc),
            hashlib.sha256(payload).hexdigest(),
            "validated",
        )
    )
    return DataValidationPipeline(catalog).validate("snapshot-001", payload, REPORT_TIME)


def test_generator_produces_deterministic_machine_readable_compatible_report() -> None:
    current = _schema()
    previous = deepcopy(current)
    previous["schema_version"] = "0.1.0"
    generator = CompatibilityReportGenerator()

    first = generator.generate(previous, current, REPORT_TIME, _validation_report())
    second = generator.generate(previous, current, REPORT_TIME, _validation_report())

    assert first == second
    assert first.classification is CompatibilityStatus.COMPATIBLE
    assert first.severity is CompatibilitySeverity.INFO
    assert first.overall_status == "passed"
    assert first.validation_status == ValidationStatus.VALID.value
    assert first.to_dict() == second.to_dict()
    serialized = first.to_dict()
    assert serialized["target_schema"] == "war-pro/data/data-record/0.1"
    assert tuple(serialized) == (
        "report_version",
        "generation_timestamp",
        "target_schema",
        "current_schema_version",
        "compared_schema_version",
        "stability",
        "compatibility_result",
        "compatibility_classification",
        "severity",
        "overall_status",
        "breaking_changes_summary",
        "deprecated_elements_summary",
        "validation_result",
    )
    assert serialized["compatibility_result"] == {
        "is_backward_compatible": True,
        "reasons": [],
    }


def test_generator_presents_existing_breaking_assessment_without_new_rules() -> None:
    previous = _schema()
    current = deepcopy(previous)
    current["properties"]["new_required_field"] = {"type": "string"}
    current["required"].append("new_required_field")

    report = CompatibilityReportGenerator().generate(previous, current, REPORT_TIME)

    assert report.classification is CompatibilityStatus.BREAKING_CHANGE
    assert report.severity is CompatibilitySeverity.ERROR
    assert report.overall_status == "failed"
    assert report.breaking_changes == ("new required properties added: new_required_field",)


def test_generator_presents_deprecation_as_a_warning() -> None:
    previous = _schema()
    current = deepcopy(previous)
    current["deprecated_in"] = "ET-012"

    report = CompatibilityReportGenerator().generate(previous, current, REPORT_TIME)

    assert report.classification is CompatibilityStatus.COMPATIBLE_WITH_DEPRECATION
    assert report.severity is CompatibilitySeverity.WARNING
    assert report.deprecated_elements == ("schema deprecated in ET-012",)


def test_generator_rejects_missing_required_schema_metadata() -> None:
    current = _schema()
    current.pop("schema_version")

    with pytest.raises(ValidationError, match="schema_version"):
        CompatibilityReportGenerator().generate(_schema(), current, REPORT_TIME)


def test_report_schema_is_valid_json_and_declares_et010_metadata() -> None:
    schema = json.loads((SCHEMA_DIRECTORY / "compatibility_report.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/data/compatibility-report/0.1"
    assert schema["introduced_in"] == "ET-010"
    assert schema["schema_version"] == "0.1.0"
    assert set(schema["required"]) <= set(schema["properties"])
