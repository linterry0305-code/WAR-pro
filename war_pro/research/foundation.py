"""Read-only Research Record foundation; it creates no research analysis."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json
import re
from typing import Any, Mapping

from war_pro.knowledge.aggregation import (
    AGGREGATION_CONTRACT_VERSION,
    AggregatedKnowledgeValidator,
    AggregationValidationReport,
)
from war_pro.platform import ContractError, ValidationError


RESEARCH_CONTRACT_VERSION = "war-pro/research/research-record/1.0"
RESEARCH_VALIDATION_VERSION = "war-pro/research/validation/1.0"
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
_HASH = re.compile(r"^[a-f0-9]{64}$")


@dataclass(frozen=True, slots=True)
class ResearchValidationReport:
    status: str
    validation_version: str
    findings: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ResearchRecordArtifact:
    research_record: dict[str, Any]
    aggregation_validation: AggregationValidationReport
    research_validation: ResearchValidationReport


class ResearchValidator:
    """Validate the new Research Record contract and provenance only."""

    def validate(self, research_record: Mapping[str, Any]) -> ResearchValidationReport:
        findings: list[str] = []
        required = (
            "research_id", "version", "status", "created_at", "contract_version", "content_hash",
            "aggregation_reference", "knowledge_references", "citation_references",
            "source_registry_references", "coverage_declarations", "gap_declarations",
            "metadata", "validation_evidence", "provenance",
        )
        for field in required:
            if field not in research_record:
                findings.append(f"{field}: required")
        if research_record.get("contract_version") != RESEARCH_CONTRACT_VERSION:
            findings.append("contract_version: incompatible")
        if research_record.get("status") != "validated":
            findings.append("status: must be validated")
        if not isinstance(research_record.get("version"), str) or not _SEMVER.fullmatch(research_record["version"]):
            findings.append("version: must be semantic version")
        if not isinstance(research_record.get("content_hash"), str) or not _HASH.fullmatch(research_record["content_hash"]):
            findings.append("content_hash: must be a SHA-256 hexadecimal hash")
        aggregation = research_record.get("aggregation_reference")
        if not isinstance(aggregation, Mapping):
            findings.append("aggregation_reference: must be an object")
        else:
            if aggregation.get("contract_version") != AGGREGATION_CONTRACT_VERSION:
                findings.append("aggregation_reference.contract_version: incompatible")
            if not _HASH.fullmatch(str(aggregation.get("content_hash", ""))):
                findings.append("aggregation_reference.content_hash: invalid")
        knowledge = research_record.get("knowledge_references")
        sources = research_record.get("source_registry_references")
        citations = research_record.get("citation_references")
        coverage = research_record.get("coverage_declarations")
        gaps = research_record.get("gap_declarations")
        expected_count = len(knowledge) if isinstance(knowledge, list) else 0
        if expected_count < 2:
            findings.append("knowledge_references: requires at least two records")
        for field, value in (("source_registry_references", sources), ("citation_references", citations), ("coverage_declarations", coverage), ("gap_declarations", gaps)):
            if not isinstance(value, list) or len(value) != expected_count:
                findings.append(f"{field}: must retain one declaration per Knowledge reference")
        provenance = research_record.get("provenance")
        if not isinstance(provenance, Mapping) or provenance.get("research_mode") != "reference_provenance_only":
            findings.append("provenance: must declare reference_provenance_only")
        elif any(provenance.get(name) is not False for name in ("source_content_modified", "analysis_performed", "inference_performed", "conflicts_resolved", "trust_decision_made")):
            findings.append("provenance: forbidden research intelligence action declared")
        if research_record.get("content_hash") != _hash(_hash_material(research_record)):
            findings.append("content_hash: does not match canonical Research Record material")
        return ResearchValidationReport("valid" if not findings else "invalid", RESEARCH_VALIDATION_VERSION, tuple(sorted(findings)))


class ResearchBuilder:
    """Build a deterministic Research Record from an already-valid Aggregation Record."""

    def __init__(self, aggregation_validator: AggregatedKnowledgeValidator | None = None, validator: ResearchValidator | None = None) -> None:
        self._aggregation_validator = aggregation_validator or AggregatedKnowledgeValidator()
        self._validator = validator or ResearchValidator()

    def build(
        self,
        aggregation_record: Mapping[str, Any],
        created_at: datetime,
        *,
        version: str = "1.0.0",
        metadata: Mapping[str, Any] | None = None,
    ) -> ResearchRecordArtifact:
        if not isinstance(created_at, datetime) or created_at.tzinfo is None:
            raise ValidationError("created_at must be a timezone-aware datetime")
        if not isinstance(aggregation_record, Mapping):
            raise ValidationError("aggregation_record must be a mapping")
        if not _SEMVER.fullmatch(version):
            raise ValidationError("version must be a semantic version")
        if metadata is not None and not isinstance(metadata, Mapping):
            raise ValidationError("metadata must be a mapping when declared")
        normalized_metadata = _canonical_value(metadata or {})
        aggregation_validation = self._aggregation_validator.validate(aggregation_record)
        if aggregation_validation.status != "valid":
            raise ContractError("aggregation record failed Aggregation Contract validation")
        record = self._record(aggregation_record, created_at, version, normalized_metadata, aggregation_validation)
        validation = self._validator.validate(record)
        if validation.status != "valid":
            raise ContractError("research record failed Research Contract validation")
        return ResearchRecordArtifact(record, aggregation_validation, validation)

    @staticmethod
    def _record(
        aggregation: Mapping[str, Any],
        created_at: datetime,
        version: str,
        metadata: Mapping[str, Any],
        aggregation_validation: AggregationValidationReport,
    ) -> dict[str, Any]:
        record: dict[str, Any] = {
            "research_id": "pending",
            "version": version,
            "status": "validated",
            "created_at": created_at.isoformat(),
            "contract_version": RESEARCH_CONTRACT_VERSION,
            "content_hash": "0" * 64,
            "aggregation_reference": {
                "aggregation_id": aggregation["aggregation_id"],
                "version": aggregation["version"],
                "contract_version": aggregation["contract_version"],
                "content_hash": aggregation["content_hash"],
            },
            "knowledge_references": deepcopy(list(aggregation["knowledge_references"])),
            "citation_references": deepcopy(list(aggregation["citation_references"])),
            "source_registry_references": deepcopy(list(aggregation["source_registry_references"])),
            "coverage_declarations": deepcopy(list(aggregation["coverage_declarations"])),
            "gap_declarations": deepcopy(list(aggregation["gap_declarations"])),
            "metadata": dict(metadata),
            "validation_evidence": {
                "aggregation_validation_version": aggregation_validation.validation_version,
                "aggregation_validation_status": aggregation_validation.status,
                "constituent_validation": deepcopy(aggregation["provenance"]["constituent_validation"]),
            },
            "provenance": {
                "research_mode": "reference_provenance_only",
                "source_content_modified": False,
                "analysis_performed": False,
                "inference_performed": False,
                "conflicts_resolved": False,
                "trust_decision_made": False,
            },
        }
        digest = _hash(_hash_material(record))
        record["content_hash"] = digest
        record["research_id"] = f"res-{digest[:24]}"
        return record


def _hash_material(record: Mapping[str, Any]) -> dict[str, Any]:
    material = deepcopy(dict(record))
    material["research_id"] = "pending"
    material["content_hash"] = "0" * 64
    return material


def _canonical_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical_value(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [_canonical_value(item) for item in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise ValidationError("research metadata must be JSON-compatible")


def _hash(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(encoded).hexdigest()
