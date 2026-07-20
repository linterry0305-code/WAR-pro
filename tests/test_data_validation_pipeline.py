from __future__ import annotations

import hashlib
from datetime import datetime, timezone

import pytest

from war_pro.data import (
    DataValidationPipeline,
    InMemoryDataCatalog,
    SourceDefinition,
    SourceSnapshot,
    ValidationStage,
    ValidationStageStatus,
    ValidationStatus,
)


VALIDATION_TIME = datetime(2026, 7, 19, 8, 0, tzinfo=timezone.utc)


def _catalog(snapshot_status: str = "validated") -> tuple[InMemoryDataCatalog, bytes]:
    payload = b"snapshot-content"
    catalog = InMemoryDataCatalog()
    catalog.add_source(SourceDefinition("twse", "TWSE", 100, "public", "terms"))
    catalog.add_snapshot(
        SourceSnapshot(
            "snapshot-001",
            "twse",
            datetime(2026, 7, 19, tzinfo=timezone.utc),
            hashlib.sha256(payload).hexdigest(),
            snapshot_status,  # type: ignore[arg-type]
        )
    )
    return catalog, payload


def test_pipeline_returns_stable_valid_report_for_identical_input() -> None:
    catalog, payload = _catalog()
    pipeline = DataValidationPipeline(catalog)

    first = pipeline.validate("snapshot-001", payload, VALIDATION_TIME)
    second = pipeline.validate("snapshot-001", payload, VALIDATION_TIME)

    assert first == second
    assert first.overall_status is ValidationStatus.VALID
    assert tuple(stage.stage for stage in first.stages) == (
        ValidationStage.CONTRACT,
        ValidationStage.REFERENCE,
        ValidationStage.INTEGRITY,
        ValidationStage.AGGREGATION,
    )
    assert first.to_dict() == second.to_dict()


@pytest.mark.parametrize(
    ("snapshot_status", "payload", "expected"),
    [
        ("partial", b"snapshot-content", ValidationStatus.INCOMPLETE),
        ("failed", b"snapshot-content", ValidationStatus.INVALID),
        ("validated", b"wrong", ValidationStatus.INVALID),
    ],
)
def test_pipeline_reports_incomplete_and_invalid_states(
    snapshot_status: str, payload: bytes, expected: ValidationStatus
) -> None:
    catalog, expected_payload = _catalog(snapshot_status)
    actual_payload = expected_payload if snapshot_status != "validated" else payload

    report = DataValidationPipeline(catalog).validate("snapshot-001", actual_payload, VALIDATION_TIME)

    assert report.overall_status is expected


def test_pipeline_reports_missing_reference_and_contract_violation() -> None:
    catalog, payload = _catalog()
    pipeline = DataValidationPipeline(catalog)

    missing = pipeline.validate("unknown", payload, VALIDATION_TIME)
    contract = pipeline.validate("snapshot-001", "not-bytes", VALIDATION_TIME)  # type: ignore[arg-type]

    assert missing.overall_status is ValidationStatus.MISSING_REFERENCE
    assert contract.overall_status is ValidationStatus.CONTRACT_VIOLATION
    assert contract.stages[1].status is ValidationStageStatus.NOT_EVALUATED
