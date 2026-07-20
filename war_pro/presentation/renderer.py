from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Mapping

from war_pro.data import GovernedSnapshot, ValidationStatus
from war_pro.evidence import EvidencePackage
from war_pro.platform import ContractError

MORNING_REPORT_CONTRACT_VERSION = "war-pro/presentation/morning-report/1.0"


def _plain(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, tuple | list):
        return [_plain(item) for item in value]
    return value


def _canonical_json(value: Any) -> str:
    return json.dumps(_plain(value), ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _markdown_cell(value: Any) -> str:
    if value is None:
        return "unavailable in this Snapshot"
    if isinstance(value, (list, tuple)):
        return ", ".join(_markdown_cell(item) for item in value) or "unavailable in this Snapshot"
    return str(value).replace("|", r"\|").replace("\n", " ")


def _factual_payload_value(payload: Mapping[str, Any], key: str) -> str:
    return _markdown_cell(payload.get(key))


def _tag_list(values: tuple[str, ...]) -> str:
    return " ".join(f"`{value}`" for value in values) or "`none`"


def _candidate_list(payload: Mapping[str, Any]) -> str:
    candidates = payload.get("candidate_list")
    if not isinstance(candidates, (list, tuple)) or not candidates:
        return "unavailable in this Snapshot"
    if all(isinstance(candidate, Mapping) for candidate in candidates):
        keys = tuple(sorted({key for candidate in candidates for key in candidate}))
        header = "| " + " | ".join(_markdown_cell(key) for key in keys) + " |"
        divider = "| " + " | ".join("---" for _ in keys) + " |"
        rows = [
            "| " + " | ".join(_markdown_cell(candidate.get(key)) for key in keys) + " |"
            for candidate in candidates
        ]
        return "\n".join((header, divider, *rows))
    return "\n".join(f"- {_markdown_cell(candidate)}" for candidate in candidates)


@dataclass(frozen=True, slots=True)
class MorningReport:
    report_id: str
    contract_version: str
    snapshot_id: str
    evidence_package_id: str
    rendered_at: datetime
    content: str


class MorningReportRenderer:
    """Read-only deterministic rendering of matching governed inputs."""

    def render(self, governed_snapshot: GovernedSnapshot, evidence: EvidencePackage) -> MorningReport:
        self._validate(governed_snapshot, evidence)
        source = governed_snapshot.source
        snapshot = governed_snapshot.snapshot
        record = governed_snapshot.record
        item = evidence.items[0]
        endpoint = _factual_payload_value(record.payload, "endpoint")
        candidate_list = _candidate_list(record.payload) if record.record_type == "candidate_list" else "unavailable in this Snapshot"
        coverage = _tag_list(evidence.coverage.covered)
        not_covered = _tag_list(evidence.coverage.not_covered)
        gaps = _tag_list(tuple(gap.code for gap in evidence.gaps))
        gap_details = "\n".join(f"- `{gap.code}`: {gap.description}" for gap in evidence.gaps)
        market_data = _canonical_json(record.payload)
        content = "\n".join(
            (
                "# WAR Pro Morning Report",
                "",
                "## Quick Facts",
                "| Fact | Value |",
                "| --- | --- |",
                f"| Source | {source.source_id} - {source.name} |",
                f"| As-of time | {snapshot.retrieved_at.isoformat()} |",
                f"| Validation status | {governed_snapshot.validation.overall_status.value} |",
                f"| Record type | {record.record_type} |",
                f"| Source dataset date | {_factual_payload_value(record.payload, 'date')} |",
                f"| Source dataset status | {_factual_payload_value(record.payload, 'stat')} |",
                "",
                "## Contents",
                "- [Market Overview](#market-overview)",
                "- [Evidence Coverage](#evidence-coverage)",
                "- [Gaps and Limitations](#gaps-and-limitations)",
                "- [Candidate List](#candidate-list)",
                "- [Audit Detail](#audit-detail)",
                "",
                "## Market Overview",
                "| Source-provided fact | Value |",
                "| --- | --- |",
                f"| Endpoint | {endpoint} |",
                f"| Available field labels | {_factual_payload_value(record.payload, 'fields')} |",
                "",
                "## Evidence Coverage",
                f"- Covered: {coverage}",
                f"- Not covered: {not_covered}",
                "",
                "## Gaps and Limitations",
                f"- Declared gaps: {gaps}",
                "",
                "## Candidate List",
                candidate_list,
                "",
                "## Audit Detail",
                "<details>",
                "<summary>Open immutable source, provenance, contract, and full raw-record details</summary>",
                "",
                "### Report Identity",
                f"- Report contract version: {MORNING_REPORT_CONTRACT_VERSION}",
                f"- Snapshot ID: {snapshot.snapshot_id}",
                f"- Evidence Package ID: {evidence.package_id}",
                "",
                "### Provenance and Validation",
                f"- Endpoint / provenance: {endpoint}",
                f"- Content hash: {snapshot.content_hash}",
                f"- Validation contract version: {governed_snapshot.validation.validation_version}",
                f"- Source contract version: {item.source_contract_version}",
                "",
                "### Gap Detail",
                gap_details,
                "",
                "### Full Raw Source Record",
                "```json",
                market_data,
                "```",
                "</details>",
                "",
            )
        )
        return MorningReport(
            report_id=f"morning-report-{snapshot.snapshot_id}",
            contract_version=MORNING_REPORT_CONTRACT_VERSION,
            snapshot_id=snapshot.snapshot_id,
            evidence_package_id=evidence.package_id,
            rendered_at=snapshot.retrieved_at,
            content=content,
        )

    @staticmethod
    def _validate(governed_snapshot: GovernedSnapshot, evidence: EvidencePackage) -> None:
        if not isinstance(governed_snapshot, GovernedSnapshot):
            raise ContractError("Morning Report requires a GovernedSnapshot")
        if not isinstance(evidence, EvidencePackage):
            raise ContractError("Morning Report requires an EvidencePackage")
        if governed_snapshot.validation.overall_status is not ValidationStatus.VALID:
            raise ContractError("Morning Report requires a Snapshot with valid validation status")
        if not evidence.items:
            raise ContractError("Morning Report requires Evidence items")
        snapshot = governed_snapshot.snapshot
        for item in evidence.items:
            if (
                item.snapshot_id != snapshot.snapshot_id
                or item.source_id != snapshot.source_id
                or item.content_hash != snapshot.content_hash
                or item.acquisition_time != snapshot.retrieved_at
            ):
                raise ContractError("Morning Report input provenance does not match the Snapshot")
