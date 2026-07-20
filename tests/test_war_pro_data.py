from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from war_pro.data import DataRecord, InMemoryDataCatalog, SourceDefinition, SourceSnapshot
from war_pro.platform import NotFoundError, ValidationError


def _source() -> SourceDefinition:
    return SourceDefinition(
        source_id="twse",
        name="TWSE",
        trust_score=100,
        classification="public",
        terms_reference="https://example.test/terms",
    )


def _snapshot() -> SourceSnapshot:
    return SourceSnapshot(
        snapshot_id="snapshot-001",
        source_id="twse",
        retrieved_at=datetime(2026, 7, 19, tzinfo=timezone.utc),
        content_hash="abc123",
        status="validated",
    )


def _record() -> DataRecord:
    return DataRecord(
        record_id="record-001",
        snapshot_id="snapshot-001",
        source_id="twse",
        record_type="daily_price",
        observed_at=datetime(2026, 7, 18, tzinfo=timezone.utc),
        payload={"symbol": "2330", "close": 1000, "context": {"currency": "TWD"}},
    )


def test_catalog_preserves_provenance_and_returns_immutable_records() -> None:
    catalog = InMemoryDataCatalog()
    catalog.add_source(_source())
    catalog.add_snapshot(_snapshot())
    catalog.add_record(_record())

    records = catalog.list_records("snapshot-001")

    assert records == (_record(),)
    with pytest.raises(TypeError):
        records[0].payload["close"] = 1
    with pytest.raises(TypeError):
        records[0].payload["context"]["currency"] = "USD"


def test_catalog_rejects_unknown_and_mismatched_provenance() -> None:
    catalog = InMemoryDataCatalog()
    with pytest.raises(NotFoundError):
        catalog.add_snapshot(_snapshot())

    catalog.add_source(_source())
    catalog.add_snapshot(_snapshot())
    wrong_source = DataRecord(
        record_id="record-002",
        snapshot_id="snapshot-001",
        source_id="other",
        record_type="daily_price",
        observed_at=datetime(2026, 7, 18, tzinfo=timezone.utc),
        payload={},
    )
    with pytest.raises(ValidationError, match="must match"):
        catalog.add_record(wrong_source)


def test_models_validate_required_fields() -> None:
    with pytest.raises(ValidationError, match="trust_score"):
        SourceDefinition("id", "name", 101, "public", "terms")
    with pytest.raises(ValidationError, match="payload"):
        DataRecord("id", "snapshot", "source", "kind", datetime.now(timezone.utc), [])


@pytest.mark.parametrize(
    "schema_name",
    ["source_definition.schema.json", "source_snapshot.schema.json", "data_record.schema.json"],
)
def test_concrete_data_schemas_are_valid_json(schema_name: str) -> None:
    path = Path("schemas/data") / schema_name
    schema = json.loads(path.read_text(encoding="utf-8"))
    assert schema["$id"].endswith("/0.1")
    assert schema["required"]
