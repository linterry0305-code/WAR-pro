from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import pytest

from war_pro.data import assess_backward_compatibility


SCHEMA_DIRECTORY = Path("schemas/data")
SCHEMA_NAMES = (
    "source_definition.schema.json",
    "source_snapshot.schema.json",
    "data_record.schema.json",
)
METADATA_FIELDS = {
    "schema_version",
    "compatibility",
    "stability",
    "introduced_in",
    "deprecated_in",
}


def _schema(name: str) -> dict[str, object]:
    return json.loads((SCHEMA_DIRECTORY / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize("schema_name", SCHEMA_NAMES)
def test_schema_metadata_describes_et006_contract_evolution(schema_name: str) -> None:
    schema = _schema(schema_name)

    assert METADATA_FIELDS <= schema.keys()
    assert schema["schema_version"] == "0.2.0"
    assert schema["compatibility"] == "backward-compatible-with-0.1"
    assert schema["stability"] == "experimental"
    assert schema["introduced_in"] == "ET-006"
    assert schema["deprecated_in"] is None


@pytest.mark.parametrize("schema_name", SCHEMA_NAMES)
def test_backward_compatibility_allows_metadata_only_evolution(schema_name: str) -> None:
    current = _schema(schema_name)
    previous = {
        key: deepcopy(value)
        for key, value in current.items()
        if key not in METADATA_FIELDS
    }

    result = assess_backward_compatibility(previous, current)

    assert result.is_backward_compatible
    assert result.reasons == ()


def test_breaking_change_detection_rejects_new_required_property() -> None:
    previous = _schema("data_record.schema.json")
    breaking = deepcopy(previous)
    breaking["properties"]["new_required_field"] = {"type": "string"}
    breaking["required"].append("new_required_field")

    result = assess_backward_compatibility(previous, breaking)

    assert not result.is_backward_compatible
    assert result.reasons == ("new required properties added: new_required_field",)
