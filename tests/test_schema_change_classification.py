from __future__ import annotations

import json
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

import pytest

from war_pro.data import (
    CompatibilityHint,
    SchemaChangeClassifier,
    SchemaChangeType,
    assess_backward_compatibility,
)
from war_pro.platform import ValidationError


CLASSIFICATION_TIME = datetime(2026, 7, 19, 10, 0, tzinfo=timezone.utc)
SCHEMA_DIRECTORY = Path("schemas/data")


def _schema() -> dict[str, object]:
    return json.loads((SCHEMA_DIRECTORY / "data_record.schema.json").read_text(encoding="utf-8"))


def test_classifier_reports_atomic_changes_in_stable_path_order() -> None:
    previous = _schema()
    current = deepcopy(previous)
    current["schema_version"] = "0.3.0"
    current["properties"]["priority"] = {"type": "integer", "minimum": 0}
    current["properties"]["record_type"]["type"] = "integer"
    current["deprecated_in"] = "ET-013"
    compatibility = assess_backward_compatibility(previous, current)

    first = SchemaChangeClassifier().classify(previous, current, CLASSIFICATION_TIME, compatibility)
    second = SchemaChangeClassifier().classify(previous, current, CLASSIFICATION_TIME, compatibility)

    assert first == second
    assert tuple(change.target_path for change in first.changes) == tuple(sorted(change.target_path for change in first.changes))
    assert [change.change_type for change in first.changes] == [
        SchemaChangeType.DEPRECATION,
        SchemaChangeType.ADDITION,
        SchemaChangeType.TYPE_CHANGE,
        SchemaChangeType.METADATA_CHANGE,
    ]
    assert {change.compatibility_hint for change in first.changes} == {CompatibilityHint.INCOMPATIBLE}
    assert first.to_dict() == second.to_dict()


def test_classifier_classifies_removal_constraints_and_documentation_without_assessing_compatibility() -> None:
    previous = _schema()
    previous["properties"]["record_type"]["description"] = "record category"
    current = deepcopy(previous)
    current["properties"].pop("record_type")
    current["required"].remove("record_type")
    current["additionalProperties"] = True

    report = SchemaChangeClassifier().classify(previous, current, CLASSIFICATION_TIME)

    assert [change.change_type for change in report.changes] == [
        SchemaChangeType.CONSTRAINT_CHANGE,
        SchemaChangeType.REMOVAL,
        SchemaChangeType.CONSTRAINT_CHANGE,
    ]
    assert {change.compatibility_hint for change in report.changes} == {CompatibilityHint.NOT_PROVIDED}


def test_classifier_rejects_invalid_property_contract() -> None:
    current = _schema()
    current["properties"] = []

    with pytest.raises(ValidationError, match="properties"):
        SchemaChangeClassifier().classify(_schema(), current, CLASSIFICATION_TIME)


def test_schema_change_classification_contract_is_valid_json() -> None:
    schema = json.loads((SCHEMA_DIRECTORY / "schema_change_classification.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/data/schema-change-classification/0.1"
    assert schema["introduced_in"] == "ET-011"
    assert set(schema["required"]) <= set(schema["properties"])
