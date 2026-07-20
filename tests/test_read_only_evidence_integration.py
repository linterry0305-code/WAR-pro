from __future__ import annotations

import json
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import pytest

from war_pro.data import InMemoryDataCatalog, ManualTwseSnapshotAcquirer, ValidationStatus
from war_pro.evidence import EvidencePackageGenerator
from war_pro.platform import ContractError

FIXTURE = b'[{"Date":"2026-07-18","Index":"Taiwan Weighted"}]'
TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def _snapshot():
    return ManualTwseSnapshotAcquirer(InMemoryDataCatalog(), fetch=lambda _: FIXTURE).acquire(TIME)


def test_valid_snapshot_generates_deterministic_evidence_package() -> None:
    snapshot = _snapshot()
    generator = EvidencePackageGenerator()

    first = generator.generate(snapshot)
    second = generator.generate(snapshot)

    assert first == second
    assert first.generated_at == snapshot.snapshot.retrieved_at
    assert first.items[0].snapshot_id == snapshot.snapshot.snapshot_id
    assert first.items[0].source_id == snapshot.source.source_id
    assert first.items[0].content_hash == snapshot.snapshot.content_hash
    assert first.items[0].source_contract_version == "war-pro/data/governed-snapshot/1.0"


def test_evidence_is_immutable_and_does_not_modify_snapshot() -> None:
    snapshot = _snapshot()
    original_payload = snapshot.record.payload
    package = EvidencePackageGenerator().generate(snapshot)

    with pytest.raises(TypeError):
        package.items[0].observation["data"] = ()
    with pytest.raises(TypeError):
        package.items[0].observation["data"][0]["Index"] = "changed"

    assert snapshot.record.payload == original_payload
    assert package.items[0].observation == original_payload


def test_coverage_and_gaps_are_explicit() -> None:
    package = EvidencePackageGenerator().generate(_snapshot())

    assert "twse_market_index_dataset" in package.coverage.covered
    assert "global_market_data" in package.coverage.not_covered
    assert tuple(gap.code for gap in package.gaps) == (
        "global_market_data_unavailable",
        "individual_security_analysis_unsupported",
        "knowledge_unavailable",
        "otc_market_data_unavailable",
    )


def test_invalid_snapshot_is_rejected_without_repair() -> None:
    snapshot = _snapshot()
    invalid_report = replace(snapshot.validation, overall_status=ValidationStatus.INVALID)

    with pytest.raises(ContractError, match="valid validation status"):
        EvidencePackageGenerator().generate(replace(snapshot, validation=invalid_report))


def test_evidence_contract_is_versioned_json_schema() -> None:
    schema = json.loads(Path("schemas/evidence/evidence_package.schema.json").read_text(encoding="utf-8-sig"))

    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["contract_version"]["const"] == "war-pro/evidence/evidence-package/1.0"
