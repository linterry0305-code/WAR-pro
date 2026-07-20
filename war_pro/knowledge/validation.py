from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
import re
from typing import Any, Mapping


KNOWLEDGE_CONTRACT_VERSION = "war-pro/knowledge/knowledge-record/1.0"
SOURCE_REGISTRY_CONTRACT_VERSION = "war-pro/knowledge/source-registry-entry/1.0"
KNOWLEDGE_VALIDATION_VERSION = "war-pro/knowledge/validation-report/1.0"

_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
_HASH = re.compile(r"^[a-f0-9]{64}$")


class KnowledgeValidationStatus(StrEnum):
    VALID = "valid"
    INCOMPLETE = "incomplete"
    INVALID = "invalid"
    CONTRACT_VIOLATION = "contract_violation"
    REFERENCE_VIOLATION = "reference_violation"
    CITATION_VIOLATION = "citation_violation"
    COVERAGE_VIOLATION = "coverage_violation"
    GAP_VIOLATION = "gap_violation"
    VERSION_INCOMPATIBLE = "version_incompatible"
    SOURCE_REGISTRY_VIOLATION = "source_registry_violation"


class KnowledgeValidationStage(StrEnum):
    CONTRACT = "contract_validation"
    REFERENCE = "reference_validation"
    CITATION = "citation_validation"
    COVERAGE = "coverage_validation"
    GAP = "gap_validation"
    COMPATIBILITY = "compatibility_validation"
    SOURCE_REGISTRY = "source_registry_validation"
    AGGREGATION = "aggregation"


@dataclass(frozen=True, slots=True)
class KnowledgeValidationFinding:
    code: KnowledgeValidationStatus
    stage: KnowledgeValidationStage
    path: str
    message: str


@dataclass(frozen=True, slots=True)
class KnowledgeValidationStageResult:
    stage: KnowledgeValidationStage
    status: KnowledgeValidationStatus
    findings: tuple[KnowledgeValidationFinding, ...] = ()


@dataclass(frozen=True, slots=True)
class KnowledgeValidationReport:
    validation_timestamp: datetime
    target_knowledge_id: str
    target_knowledge_version: str
    source_registry_id: str
    knowledge_contract_version: str
    source_contract_version: str
    validation_version: str
    stages: tuple[KnowledgeValidationStageResult, ...]
    overall_status: KnowledgeValidationStatus
    findings: tuple[KnowledgeValidationFinding, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "validation_timestamp": self.validation_timestamp.isoformat(),
            "target_knowledge_id": self.target_knowledge_id,
            "target_knowledge_version": self.target_knowledge_version,
            "source_registry_id": self.source_registry_id,
            "knowledge_contract_version": self.knowledge_contract_version,
            "source_contract_version": self.source_contract_version,
            "validation_version": self.validation_version,
            "stages": [
                {"stage": result.stage.value, "status": result.status.value, "findings": [_finding_dict(item) for item in result.findings]}
                for result in self.stages
            ],
            "overall_status": self.overall_status.value,
            "findings": [_finding_dict(item) for item in self.findings],
        }


_SEVERITY = {status: index for index, status in enumerate(KnowledgeValidationStatus)}


class KnowledgeValidationPipeline:
    """Deterministic, read-only validation for Knowledge and Source Registry contracts."""

    def __init__(self, validation_version: str = KNOWLEDGE_VALIDATION_VERSION) -> None:
        self._validation_version = validation_version

    def validate(self, knowledge_record: Mapping[str, Any], source_registry_entry: Mapping[str, Any], validation_timestamp: datetime) -> KnowledgeValidationReport:
        knowledge = knowledge_record if isinstance(knowledge_record, Mapping) else {}
        source = source_registry_entry if isinstance(source_registry_entry, Mapping) else {}
        stages = (
            self._contract_stage(knowledge, source, validation_timestamp),
            self._reference_stage(knowledge, source),
            self._citation_stage(knowledge, source),
            self._coverage_stage(knowledge),
            self._gap_stage(knowledge),
            self._compatibility_stage(knowledge, source),
            self._source_registry_stage(source, knowledge),
        )
        findings = tuple(sorted((item for stage in stages for item in stage.findings), key=lambda item: (item.stage.value, item.code.value, item.path, item.message)))
        overall = _worst(item.code for item in findings)
        aggregation = KnowledgeValidationStageResult(KnowledgeValidationStage.AGGREGATION, overall, findings)
        return KnowledgeValidationReport(
            validation_timestamp=validation_timestamp,
            target_knowledge_id=_text(knowledge.get("knowledge_id")),
            target_knowledge_version=_text(knowledge.get("version")),
            source_registry_id=_text(source.get("source_id")),
            knowledge_contract_version=_text(knowledge.get("contract_version")),
            source_contract_version=_text(source.get("contract_version")),
            validation_version=self._validation_version,
            stages=(*stages, aggregation), overall_status=overall, findings=findings,
        )

    def _contract_stage(self, knowledge: Mapping[str, Any], source: Mapping[str, Any], timestamp: datetime) -> KnowledgeValidationStageResult:
        findings: list[KnowledgeValidationFinding] = []
        if not isinstance(timestamp, datetime):
            findings.append(_new(KnowledgeValidationStatus.CONTRACT_VIOLATION, KnowledgeValidationStage.CONTRACT, "validation_timestamp", "must be a datetime"))
        _require(knowledge, ("knowledge_id", "version", "status", "references", "content_hash", "coverage", "gaps", "contract_version"), KnowledgeValidationStage.CONTRACT, findings)
        _require(source, ("source_id", "version", "status", "name", "provider", "category", "trust_level", "verification_status", "canonical_locator", "terms_reference", "source_metadata_hash", "contract_version"), KnowledgeValidationStage.CONTRACT, findings)
        for name, value in (("knowledge.version", knowledge.get("version")), ("source.version", source.get("version"))):
            if not isinstance(value, str) or not _SEMVER.fullmatch(value):
                findings.append(_new(KnowledgeValidationStatus.CONTRACT_VIOLATION, KnowledgeValidationStage.CONTRACT, name, "must be a semantic version"))
        for name, value in (("knowledge.content_hash", knowledge.get("content_hash")), ("source.source_metadata_hash", source.get("source_metadata_hash"))):
            if not isinstance(value, str) or not _HASH.fullmatch(value):
                findings.append(_new(KnowledgeValidationStatus.CONTRACT_VIOLATION, KnowledgeValidationStage.CONTRACT, name, "must be a SHA-256 hexadecimal hash"))
        return _stage(KnowledgeValidationStage.CONTRACT, findings)

    def _reference_stage(self, knowledge: Mapping[str, Any], source: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        findings: list[KnowledgeValidationFinding] = []
        references = knowledge.get("references")
        if not isinstance(references, list) or not references:
            return _stage(KnowledgeValidationStage.REFERENCE, [_new(KnowledgeValidationStatus.REFERENCE_VIOLATION, KnowledgeValidationStage.REFERENCE, "references", "must contain one or more references")])
        identifiers: set[str] = set()
        locators: set[str] = set()
        for index, reference in enumerate(references):
            path = f"references[{index}]"
            if not isinstance(reference, Mapping):
                findings.append(_new(KnowledgeValidationStatus.REFERENCE_VIOLATION, KnowledgeValidationStage.REFERENCE, path, "must be an object"))
                continue
            _require(reference, ("reference_id", "source_type", "title", "locator", "verification_status", "terms_reference"), KnowledgeValidationStage.REFERENCE, findings, path)
            identifier = reference.get("reference_id")
            if isinstance(identifier, str):
                if identifier in identifiers:
                    findings.append(_new(KnowledgeValidationStatus.REFERENCE_VIOLATION, KnowledgeValidationStage.REFERENCE, path + ".reference_id", "must be unique"))
                identifiers.add(identifier)
            locator = reference.get("locator")
            if isinstance(locator, str) and locator.strip():
                locators.add(locator.strip())
        source_locator = source.get("canonical_locator")
        if isinstance(source_locator, str) and source_locator.strip() and source_locator.strip() not in locators:
            findings.append(_new(KnowledgeValidationStatus.REFERENCE_VIOLATION, KnowledgeValidationStage.REFERENCE, "source.canonical_locator", "must match one Knowledge reference locator"))
        return _stage(KnowledgeValidationStage.REFERENCE, findings)

    def _citation_stage(self, knowledge: Mapping[str, Any], source: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        findings: list[KnowledgeValidationFinding] = []
        if knowledge.get("status") == "published":
            if not knowledge.get("published_at"):
                findings.append(_new(KnowledgeValidationStatus.CITATION_VIOLATION, KnowledgeValidationStage.CITATION, "published_at", "published Knowledge requires published_at"))
            for index, reference in enumerate(knowledge.get("references", [])):
                if not isinstance(reference, Mapping) or reference.get("verification_status") != "verified":
                    findings.append(_new(KnowledgeValidationStatus.CITATION_VIOLATION, KnowledgeValidationStage.CITATION, f"references[{index}].verification_status", "published Knowledge requires verified references"))
            if source.get("status") != "approved" or source.get("verification_status") != "verified":
                findings.append(_new(KnowledgeValidationStatus.CITATION_VIOLATION, KnowledgeValidationStage.CITATION, "source", "published Knowledge requires an approved, verified registry entry"))
        return _stage(KnowledgeValidationStage.CITATION, findings)

    def _coverage_stage(self, knowledge: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        coverage = knowledge.get("coverage")
        findings: list[KnowledgeValidationFinding] = []
        if not isinstance(coverage, list):
            findings.append(_new(KnowledgeValidationStatus.COVERAGE_VIOLATION, KnowledgeValidationStage.COVERAGE, "coverage", "must be an array"))
        elif knowledge.get("status") == "published" and not coverage:
            findings.append(_new(KnowledgeValidationStatus.COVERAGE_VIOLATION, KnowledgeValidationStage.COVERAGE, "coverage", "published Knowledge requires at least one coverage declaration"))
        elif len({item for item in coverage if isinstance(item, str)}) != len(coverage) or any(not item.strip() for item in coverage if isinstance(item, str)):
            findings.append(_new(KnowledgeValidationStatus.COVERAGE_VIOLATION, KnowledgeValidationStage.COVERAGE, "coverage", "must contain unique non-empty strings"))
        return _stage(KnowledgeValidationStage.COVERAGE, findings)

    def _gap_stage(self, knowledge: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        gaps = knowledge.get("gaps")
        if not isinstance(gaps, list):
            return _stage(KnowledgeValidationStage.GAP, [_new(KnowledgeValidationStatus.GAP_VIOLATION, KnowledgeValidationStage.GAP, "gaps", "must be an array")])
        findings: list[KnowledgeValidationFinding] = []
        codes: set[str] = set()
        for index, gap in enumerate(gaps):
            path = f"gaps[{index}]"
            if not isinstance(gap, Mapping):
                findings.append(_new(KnowledgeValidationStatus.GAP_VIOLATION, KnowledgeValidationStage.GAP, path, "must be an object"))
                continue
            _require(gap, ("code", "description"), KnowledgeValidationStage.GAP, findings, path)
            code = gap.get("code")
            if isinstance(code, str):
                if code in codes:
                    findings.append(_new(KnowledgeValidationStatus.GAP_VIOLATION, KnowledgeValidationStage.GAP, path + ".code", "must be unique"))
                codes.add(code)
        return _stage(KnowledgeValidationStage.GAP, findings)

    def _compatibility_stage(self, knowledge: Mapping[str, Any], source: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        findings: list[KnowledgeValidationFinding] = []
        if knowledge.get("contract_version") != KNOWLEDGE_CONTRACT_VERSION:
            findings.append(_new(KnowledgeValidationStatus.VERSION_INCOMPATIBLE, KnowledgeValidationStage.COMPATIBILITY, "knowledge.contract_version", "does not match supported Knowledge contract"))
        if source.get("contract_version") != SOURCE_REGISTRY_CONTRACT_VERSION:
            findings.append(_new(KnowledgeValidationStatus.VERSION_INCOMPATIBLE, KnowledgeValidationStage.COMPATIBILITY, "source.contract_version", "does not match supported Source Registry contract"))
        return _stage(KnowledgeValidationStage.COMPATIBILITY, findings)

    def _source_registry_stage(self, source: Mapping[str, Any], knowledge: Mapping[str, Any]) -> KnowledgeValidationStageResult:
        findings: list[KnowledgeValidationFinding] = []
        if source.get("status") == "approved":
            if not source.get("approved_at"):
                findings.append(_new(KnowledgeValidationStatus.SOURCE_REGISTRY_VIOLATION, KnowledgeValidationStage.SOURCE_REGISTRY, "source.approved_at", "approved source requires approved_at"))
            if source.get("trust_level") == "unrated":
                findings.append(_new(KnowledgeValidationStatus.SOURCE_REGISTRY_VIOLATION, KnowledgeValidationStage.SOURCE_REGISTRY, "source.trust_level", "approved source cannot be unrated"))
        if knowledge.get("status") == "published" and source.get("status") != "approved":
            findings.append(_new(KnowledgeValidationStatus.SOURCE_REGISTRY_VIOLATION, KnowledgeValidationStage.SOURCE_REGISTRY, "source.status", "published Knowledge requires an approved source"))
        return _stage(KnowledgeValidationStage.SOURCE_REGISTRY, findings)


def _text(value: Any) -> str:
    return value.strip() if isinstance(value, str) and value.strip() else "unavailable"


def _require(record: Mapping[str, Any], fields: tuple[str, ...], stage: KnowledgeValidationStage, findings: list[KnowledgeValidationFinding], prefix: str = "") -> None:
    for field in fields:
        value = record.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            path = f"{prefix}.{field}" if prefix else field
            findings.append(_new(KnowledgeValidationStatus.CONTRACT_VIOLATION, stage, path, "is required"))


def _new(code: KnowledgeValidationStatus, stage: KnowledgeValidationStage, path: str, message: str) -> KnowledgeValidationFinding:
    return KnowledgeValidationFinding(code, stage, path, message)


def _stage(stage: KnowledgeValidationStage, findings: list[KnowledgeValidationFinding]) -> KnowledgeValidationStageResult:
    ordered = tuple(sorted(findings, key=lambda item: (item.code.value, item.path, item.message)))
    return KnowledgeValidationStageResult(stage, _worst(item.code for item in ordered), ordered)


def _worst(statuses: Any) -> KnowledgeValidationStatus:
    return max((KnowledgeValidationStatus.VALID, *statuses), key=_SEVERITY.__getitem__)


def _finding_dict(item: KnowledgeValidationFinding) -> dict[str, str]:
    return {"code": item.code.value, "stage": item.stage.value, "path": item.path, "message": item.message}
