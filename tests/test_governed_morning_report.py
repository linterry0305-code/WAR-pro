from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import pytest

from war_pro.data import DataRecord, ValidationStatus
from war_pro.evidence import EvidencePackageGenerator
from war_pro.platform import ContractError
from war_pro.presentation import MorningReportRenderer
from test_read_only_evidence_integration import _snapshot


def _inputs():
    snapshot = _snapshot()
    return snapshot, EvidencePackageGenerator().generate(snapshot)


def test_renderer_produces_a_deterministic_governed_report() -> None:
    snapshot, evidence = _inputs()
    renderer = MorningReportRenderer()

    first = renderer.render(snapshot, evidence)
    second = renderer.render(snapshot, evidence)

    assert first == second
    assert first.snapshot_id == snapshot.snapshot.snapshot_id
    assert first.rendered_at == snapshot.snapshot.retrieved_at
    assert "## Quick Facts" in first.content
    assert "## Contents" in first.content
    assert "## Market Overview" in first.content
    assert "## Evidence Coverage" in first.content
    assert "## Gaps and Limitations" in first.content
    assert "## Candidate List\nunavailable in this Snapshot" in first.content
    assert "## Audit Detail" in first.content
    assert "### Full Raw Source Record" in first.content


def test_renderer_preserves_read_only_inputs() -> None:
    snapshot, evidence = _inputs()
    source_payload = snapshot.record.payload
    evidence_item = evidence.items[0]

    MorningReportRenderer().render(snapshot, evidence)

    assert snapshot.record.payload == source_payload
    assert evidence.items[0] == evidence_item
    with pytest.raises(TypeError):
        snapshot.record.payload["data"] = ()
    with pytest.raises(TypeError):
        evidence.items[0].observation["data"] = ()


def test_renderer_fails_closed_on_invalid_snapshot() -> None:
    snapshot, evidence = _inputs()
    invalid = replace(snapshot, validation=replace(snapshot.validation, overall_status=ValidationStatus.INVALID))

    with pytest.raises(ContractError, match="valid validation status"):
        MorningReportRenderer().render(invalid, evidence)


def test_renderer_fails_closed_on_provenance_mismatch() -> None:
    snapshot, evidence = _inputs()
    mismatched_item = replace(evidence.items[0], content_hash="different")
    mismatched_evidence = replace(evidence, items=(mismatched_item,))

    with pytest.raises(ContractError, match="provenance"):
        MorningReportRenderer().render(snapshot, mismatched_evidence)


def test_renderer_preserves_an_existing_candidate_list_without_ranking() -> None:
    snapshot, _ = _inputs()
    candidate_record = DataRecord(
        record_id=snapshot.record.record_id,
        snapshot_id=snapshot.snapshot.snapshot_id,
        source_id=snapshot.source.source_id,
        record_type="candidate_list",
        observed_at=snapshot.record.observed_at,
        payload={"candidate_list": [{"symbol": "0050", "label": "supplied"}]},
    )
    candidate_snapshot = replace(snapshot, record=candidate_record)
    candidate_evidence = EvidencePackageGenerator().generate(candidate_snapshot)

    report = MorningReportRenderer().render(candidate_snapshot, candidate_evidence)

    assert "| label | symbol |" in report.content
    assert "| supplied | 0050 |" in report.content
    candidate_section = report.content.split("## Candidate List", 1)[1].split("## Audit Detail", 1)[0]
    assert "unavailable in this Snapshot" not in candidate_section

def test_renderer_keeps_raw_payload_out_of_the_first_pass_market_overview() -> None:
    snapshot, evidence = _inputs()

    report = MorningReportRenderer().render(snapshot, evidence)

    market_overview = report.content.split("## Market Overview", 1)[1].split("## Evidence Coverage", 1)[0]
    audit_detail = report.content.split("## Audit Detail", 1)[1]
    assert "Factual source record" not in market_overview
    assert "```json" not in market_overview
    assert "### Full Raw Source Record" in audit_detail
    assert "```json" in audit_detail


def test_morning_report_contract_is_versioned_json_schema() -> None:
    schema = json.loads(Path("schemas/presentation/morning_report.schema.json").read_text(encoding="utf-8-sig"))

    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["contract_version"]["const"] == "war-pro/presentation/morning-report/1.0"

