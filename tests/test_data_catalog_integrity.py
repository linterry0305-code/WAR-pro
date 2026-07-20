from __future__ import annotations

import hashlib
from datetime import datetime, timezone

from war_pro.data import (
    DataRecord,
    InMemoryDataCatalog,
    IntegrityStatus,
    SourceDefinition,
    SourceSnapshot,
)


def _source(source_id: str) -> SourceDefinition:
    return SourceDefinition(source_id, source_id.upper(), 90, "public", "terms")


def _snapshot(snapshot_id: str, source_id: str, payload: bytes) -> SourceSnapshot:
    return SourceSnapshot(
        snapshot_id=snapshot_id,
        source_id=source_id,
        retrieved_at=datetime(2026, 7, 19, tzinfo=timezone.utc),
        content_hash=hashlib.sha256(payload).hexdigest(),
        status="validated",
    )


def test_read_only_catalog_queries_are_deterministic() -> None:
    catalog = InMemoryDataCatalog()
    catalog.add_source(_source("zeta"))
    catalog.add_source(_source("alpha"))
    payload = b"snapshot-content"
    catalog.add_snapshot(_snapshot("snapshot-b", "alpha", payload))
    catalog.add_snapshot(_snapshot("snapshot-a", "alpha", payload))
    catalog.add_record(
        DataRecord(
            "record-b", "snapshot-a", "alpha", "daily_price",
            datetime(2026, 7, 18, tzinfo=timezone.utc), {"close": 100},
        )
    )
    catalog.add_record(
        DataRecord(
            "record-a", "snapshot-a", "alpha", "daily_price",
            datetime(2026, 7, 18, tzinfo=timezone.utc), {"close": 101},
        )
    )

    assert tuple(source.source_id for source in catalog.list_sources()) == ("alpha", "zeta")
    assert tuple(snapshot.snapshot_id for snapshot in catalog.list_snapshots("alpha")) == (
        "snapshot-a", "snapshot-b",
    )
    assert tuple(record.record_id for record in catalog.list_records("snapshot-a")) == (
        "record-a", "record-b",
    )
    assert catalog.list_sources() == catalog.list_sources()


def test_snapshot_integrity_reports_matching_and_mismatched_content() -> None:
    payload = b"snapshot-content"
    catalog = InMemoryDataCatalog()
    catalog.add_source(_source("twse"))
    catalog.add_snapshot(_snapshot("snapshot-001", "twse", payload))

    assert catalog.verify_snapshot_integrity("snapshot-001", payload).status is IntegrityStatus.PASSED

    mismatch = catalog.verify_snapshot_integrity("snapshot-001", b"changed-content")
    assert mismatch.status is IntegrityStatus.INVALID_SNAPSHOT
    assert not mismatch.is_valid


def test_snapshot_integrity_reports_missing_reference_and_duplicate_identifier() -> None:
    catalog = InMemoryDataCatalog()
    assert catalog.verify_snapshot_integrity("unknown", b"payload").status is IntegrityStatus.MISSING_REFERENCE

    payload = b"snapshot-content"
    catalog.add_source(_source("twse"))
    snapshot = _snapshot("snapshot-001", "twse", payload)
    catalog.add_snapshot(snapshot)
    catalog._snapshots["alias"] = snapshot

    report = catalog.verify_snapshot_integrity("snapshot-001", payload)
    assert report.status is IntegrityStatus.DUPLICATE_IDENTIFIER


def test_snapshot_integrity_reports_contract_violation_for_non_bytes_payload() -> None:
    payload = b"snapshot-content"
    catalog = InMemoryDataCatalog()
    catalog.add_source(_source("twse"))
    catalog.add_snapshot(_snapshot("snapshot-001", "twse", payload))

    report = catalog.verify_snapshot_integrity("snapshot-001", "not-bytes")  # type: ignore[arg-type]

    assert report.status is IntegrityStatus.CONTRACT_VIOLATION
