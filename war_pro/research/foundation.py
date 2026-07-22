"""Read-only Research Record foundation; it creates no research analysis."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
from types import MappingProxyType
from typing import Any, Mapping

from jsonschema import FormatChecker
from jsonschema.validators import validator_for

from war_pro.knowledge.aggregation import (
    AggregatedKnowledgeValidator,
    AggregationValidationReport,
)
from war_pro.platform import ContractError, ValidationError


RESEARCH_CONTRACT_VERSION = "war-pro/research/research-record/1.0"
RESEARCH_VALIDATION_VERSION = "war-pro/research/validation/1.0"
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
# The contract's field list and its required members live in the published schema. No second
# whitelist is kept here. This tuple only names the collections whose multiset correspondence to
# `knowledge_references` is a Python semantic rule the schema cannot express.
_RECORD_SCOPED_DECLARATIONS = ("citation_references", "coverage_declarations", "gap_declarations")
_AGGREGATION_PROVENANCE_FIELDS = ("aggregation_mode", "content_modified", "duplicates_removed", "conflicts_resolved", "trust_decision_made")

# The loadable schema set is closed and resolved from this module's own location. There is no
# registry, resolver, version negotiation, dynamic URI, remote $ref, or network retrieval, and
# no caller may supply, override, or select a schema.
_SCHEMA_DIRECTORY = Path(__file__).resolve().parents[2] / "schemas" / "research"
_SCHEMA_PATHS: Mapping[str, Path] = MappingProxyType(
    {"research_record": _SCHEMA_DIRECTORY / "research_record.schema.json"}
)
# Read once at import and reused for the life of the process; never re-read per record and
# never cached outside process memory.
_RESEARCH_RECORD_SCHEMA: dict[str, Any] = json.loads(
    _SCHEMA_PATHS["research_record"].read_text(encoding="utf-8-sig")
)


def _research_record_schema() -> Mapping[str, Any]:
    """Return the single in-process Research Record schema.

    This is the one place schema execution is attached. S4 has built the pre-configured schema
    validator below; S5 will let its structural results reach `findings`. Nothing on the
    validation path calls either of them yet.
    """
    return _RESEARCH_RECORD_SCHEMA


# `format` is annotation-only in JSON Schema unless a checker is supplied, so a validator built
# without one would report success while checking nothing. The contract declares `date-time` on
# `created_at`, and jsonschema registers that checker only when `rfc3339-validator` is importable.
_REQUIRED_FORMAT_CHECKERS = ("date-time",)


def _build_schema_validator() -> Any:
    """Build the single pre-configured Research Record schema validator, or fail closed.

    Uses the already-loaded schema; no file is read, no schema is selected, and no registry,
    resolver, dynamic URI, or network retrieval is involved.
    """
    format_checker = FormatChecker()
    missing = tuple(name for name in _REQUIRED_FORMAT_CHECKERS if name not in format_checker.checkers)
    if missing:
        raise ContractError(
            "Research Record schema validation requires these format checkers, which are not "
            f"registered: {', '.join(missing)}. Install the approved runtime closure, which pins "
            "rfc3339-validator for date-time. Validation must fail closed rather than degrade to "
            "annotation-only behaviour."
        )
    schema = _research_record_schema()
    return validator_for(schema)(schema, format_checker=format_checker)


# Built once at import and reused; never rebuilt per record.
_RESEARCH_RECORD_SCHEMA_VALIDATOR = _build_schema_validator()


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
        # Structure is the schema's responsibility: presence, undeclared fields, types, constants,
        # patterns, and array bounds all come from `_schema_findings`. Python adds only the semantic
        # rules the published schema cannot express.
        findings: list[str] = []
        findings.extend(_schema_findings(research_record))
        findings.extend(_aggregation_reference_findings(research_record.get("aggregation_reference")))
        knowledge = research_record.get("knowledge_references")
        findings.extend(_retention_findings(research_record, knowledge))
        findings.extend(_validation_evidence_findings(research_record.get("validation_evidence"), knowledge))
        if research_record.get("content_hash") != _hash(_hash_material(research_record)):
            findings.append("content_hash: does not match canonical Research Record material")
        return ResearchValidationReport("valid" if not findings else "invalid", RESEARCH_VALIDATION_VERSION, tuple(sorted(findings)))


def _aggregation_provenance_for_research(aggregation: Mapping[str, Any]) -> dict[str, Any]:
    "Transfer only the approved Aggregation provenance facts, without defaults."
    source = aggregation.get("provenance")
    if not isinstance(source, Mapping):
        raise ContractError("Aggregation provenance is required for Research provenance transfer")
    if any(field not in source for field in _AGGREGATION_PROVENANCE_FIELDS):
        raise ContractError("Aggregation provenance transfer is incomplete")
    if source.get("aggregation_mode") != "reference_graph_only":
        raise ContractError("Aggregation provenance transfer requires reference_graph_only")
    if any(source.get(field) is not False for field in _AGGREGATION_PROVENANCE_FIELDS[1:]):
        raise ContractError("Aggregation provenance transfer requires all non-action flags to be False")
    return {field: deepcopy(source[field]) for field in _AGGREGATION_PROVENANCE_FIELDS}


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
            "aggregation_provenance": _aggregation_provenance_for_research(aggregation),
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


_SCHEMA_FINDING_PREFIX = "schema:"
_SCHEMA_ROOT_PATH = "<root>"


def _instance_path(path: Any) -> str:
    """Render a jsonschema instance path as a stable, readable location string."""
    rendered: list[str] = []
    for token in path:
        if isinstance(token, int):
            rendered.append(f"[{token}]")
        else:
            rendered.append(f".{token}" if rendered else str(token))
    return "".join(rendered) or _SCHEMA_ROOT_PATH


def _schema_findings(research_record: Any) -> list[str]:
    """Structural and format findings from the fixed, pre-configured schema validator.

    Each finding names the failing location and the JSON Schema keyword that rejected it, so the
    text stays stable across library message wording. Results are de-duplicated and sorted, so the
    output never depends on the validator's iteration order.
    """
    return sorted(
        {
            f"{_SCHEMA_FINDING_PREFIX}{_instance_path(error.absolute_path)}: {error.validator}"
            for error in _RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors(research_record)
        }
    )


def _keyed(entries: Any, keys: tuple[str, ...]) -> list[tuple[str, ...]] | None:
    """Sorted multiset of the given keys; None when the collection shape is unusable."""
    if not isinstance(entries, list):
        return None
    values: list[tuple[str, ...]] = []
    for entry in entries:
        if not isinstance(entry, Mapping):
            return None
        values.append(tuple(str(entry.get(key)) for key in keys))
    return sorted(values)


def _aggregation_reference_findings(aggregation: Any) -> list[str]:
    """Semantic checks the published schema does not express.

    The schema constrains `aggregation_id` only as `type: string` and puts no `pattern` on
    `version`, so REQ-11803 keeps both checks here. `contract_version` and `content_hash` moved to
    the schema, which states them exactly.
    """
    if not isinstance(aggregation, Mapping):
        # The schema already reports the wrong shape as `schema:aggregation_reference: type`.
        # Skip the semantic checks rather than raise a second structure finding.
        return []
    findings: list[str] = []
    identifier = aggregation.get("aggregation_id")
    if not isinstance(identifier, str) or not identifier.strip():
        findings.append("aggregation_reference.aggregation_id: required")
    version = aggregation.get("version")
    if not isinstance(version, str) or not _SEMVER.fullmatch(version):
        findings.append("aggregation_reference.version: must be semantic version")
    return findings


def _retention_findings(record: Mapping[str, Any], knowledge: Any) -> list[str]:
    findings: list[str] = []
    expected = _keyed(knowledge, ("knowledge_id",))
    for field in _RECORD_SCOPED_DECLARATIONS:
        observed = _keyed(record.get(field), ("knowledge_id",))
        if expected is None or observed is None or observed != expected:
            findings.append(f"{field}: must retain one declaration per Knowledge reference")
    expected_sources = _keyed(knowledge, ("source_registry_id", "source_registry_version"))
    observed_sources = _keyed(record.get("source_registry_references"), ("source_id", "version"))
    if expected_sources is None or observed_sources is None or observed_sources != expected_sources:
        findings.append("source_registry_references: must retain one declaration per Knowledge reference")
    return findings


def _validation_evidence_findings(evidence: Any, knowledge: Any) -> list[str]:
    """Upstream validation-evidence semantics; presence and shape belong to the schema.

    The published schema declares `validation_evidence` as `type: object` with its three required
    members, so neither is restated here. It does not constrain the members' types or values, so the
    array shape of `constituent_validation` and every status rule below remain Python semantics.
    """
    if not isinstance(evidence, Mapping):
        # Reported by the schema as `schema:validation_evidence: type`; skip the semantic checks.
        return []
    findings: list[str] = []
    if evidence.get("aggregation_validation_status") != "valid":
        findings.append("validation_evidence.aggregation_validation_status: must be valid")
    constituents = evidence.get("constituent_validation")
    if not isinstance(constituents, list):
        return [*findings, "validation_evidence.constituent_validation: must be an array"]
    expected = _keyed(knowledge, ("knowledge_id", "source_registry_id"))
    observed = _keyed(constituents, ("knowledge_id", "source_registry_id"))
    if expected is None or observed is None or observed != expected:
        findings.append("validation_evidence.constituent_validation: does not match the retained Knowledge references")
    for index, constituent in enumerate(constituents):
        if isinstance(constituent, Mapping) and constituent.get("overall_status") != "valid":
            findings.append(f"validation_evidence.constituent_validation[{index}]: constituent is not valid")
    return findings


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
