from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from war_pro.data import InMemoryDataCatalog, ManualTwseSnapshotAcquirer
from war_pro.platform import ContractError

FIXTURE = b'[{"Date":"2026-07-18","Index":"Taiwan Weighted"}]'
TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def test_manual_acquisition_creates_a_validated_reproducible_snapshot() -> None:
    catalog = InMemoryDataCatalog()
    acquired = ManualTwseSnapshotAcquirer(catalog, fetch=lambda _: FIXTURE).acquire(TIME)

    assert acquired.snapshot.status == "validated"
    assert acquired.snapshot.retrieved_at == TIME
    assert acquired.validation.overall_status.value == "valid"
    assert catalog.get_snapshot(acquired.snapshot.snapshot_id) == acquired.snapshot
    assert catalog.list_records(acquired.snapshot.snapshot_id) == (acquired.record,)


def test_same_source_payload_has_a_stable_snapshot_identity() -> None:
    first = ManualTwseSnapshotAcquirer(InMemoryDataCatalog(), fetch=lambda _: FIXTURE).acquire(TIME)
    second = ManualTwseSnapshotAcquirer(InMemoryDataCatalog(), fetch=lambda _: FIXTURE).acquire(TIME)

    assert first.snapshot.snapshot_id == second.snapshot.snapshot_id
    assert first.snapshot.content_hash == second.snapshot.content_hash
    assert first.payload == second.payload


@pytest.mark.parametrize("payload", [b"", b"not-json"])
def test_invalid_source_payload_fails_closed(payload: bytes) -> None:
    with pytest.raises(ContractError):
        ManualTwseSnapshotAcquirer(InMemoryDataCatalog(), fetch=lambda _: payload).acquire(TIME)


def test_source_failure_fails_closed() -> None:
    def unavailable(_: str) -> bytes:
        raise OSError("offline")

    with pytest.raises(ContractError):
        ManualTwseSnapshotAcquirer(InMemoryDataCatalog(), fetch=unavailable).acquire(TIME)


def test_governed_snapshot_contract_is_a_versioned_json_schema() -> None:
    schema = json.loads(Path("schemas/data/governed_snapshot.schema.json").read_text(encoding="utf-8-sig"))

    assert schema["schema_version"] == "1.0.0"
    assert schema["required"] == ["source", "snapshot", "record", "validation"]
    assert schema["properties"]["validation"]["properties"]["overall_status"]["const"] == "valid"
