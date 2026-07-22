"""Read-only, deterministic Knowledge reference-graph aggregation for WAR Pro v1.1."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
from types import MappingProxyType
from typing import Any, Mapping, Sequence

from jsonschema import FormatChecker
from jsonschema.validators import validator_for

from war_pro.platform import ContractError, ValidationError

from .validation import KnowledgeValidationPipeline, KnowledgeValidationReport, KnowledgeValidationStatus


AGGREGATION_CONTRACT_VERSION = "war-pro/knowledge/aggregated-knowledge/1.0"
AGGREGATION_VALIDATION_VERSION = "war-pro/knowledge/aggregation-validation/1.0"
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
_HASH = re.compile(r"^[a-f0-9]{64}$")
_CONTRACT_FIELDS = (
    "aggregation_id", "version", "generated_at", "contract_version", "content_hash",
    "knowledge_references", "source_registry_references", "citation_references",
    "coverage_declarations", "gap_declarations", "provenance",
)
_NON_ACTION_FLAGS = ("content_modified", "duplicates_removed", "conflicts_resolved", "trust_decision_made")
_RECORD_SCOPED_DECLARATIONS = ("citation_references", "coverage_declarations", "gap_declarations")

# The loadable schema set is closed and resolved from this module's own location. There is no
# external or caller-configurable registry/resolver, version negotiation, dynamic URI, remote
# $ref, or network retrieval, and no caller may supply, override, or select a schema. Schema
# execution is wired into AggregatedKnowledgeValidator.validate() through _schema_findings().
_SCHEMA_DIRECTORY = Path(__file__).resolve().parents[2] / "schemas" / "knowledge"
_SCHEMA_PATHS: Mapping[str, Path] = MappingProxyType(
    {"aggregated_knowledge_record": _SCHEMA_DIRECTORY / "aggregated_knowledge_record.schema.json"}
)
# Read once at import and reused for the life of the process; never re-read per record and
# never cached outside process memory.
_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA: dict[str, Any] = json.loads(
    _SCHEMA_PATHS["aggregated_knowledge_record"].read_text(encoding="utf-8-sig")
)


def _aggregated_knowledge_record_schema() -> Mapping[str, Any]:
    """Return the single in-process Aggregation Contract schema."""
    return _AGGREGATED_KNOWLEDGE_RECORD_SCHEMA


# `format` is annotation-only in JSON Schema unless a checker is supplied, so a validator built
# without one would report success while checking nothing. The contract declares `date-time` on
# `generated_at`, and jsonschema registers that checker only when `rfc3339-validator` is importable.
_REQUIRED_FORMAT_CHECKERS = ("date-time",)


def _build_schema_validator() -> Any:
    """Build the single pre-configured Aggregation Contract schema validator, or fail closed.

    Uses the already-loaded schema; no file is read, no schema is selected, and no registry,
    resolver, dynamic URI, or network retrieval is involved. This constructs a
    `Draft202012Validator` with an explicit `FormatChecker` from the fixed schema and proves
    construction succeeds; it does not resolve or traverse the schema's six local `$ref`
    occurrences, which `jsonschema` resolves lazily against instance data rather than eagerly at
    construction — full `$ref` traversal and the no-network proof are S6. This helper only
    constructs the configured validator; `_schema_findings()` is the call site that executes it
    against Aggregation records.
    """
    format_checker = FormatChecker()
    missing = tuple(name for name in _REQUIRED_FORMAT_CHECKERS if name not in format_checker.checkers)
    if missing:
        raise ContractError(
            "Aggregation Contract schema validation requires these format checkers, which are "
            f"not registered: {', '.join(missing)}. Install the approved runtime closure, which "
            "pins rfc3339-validator for date-time. Validation must fail closed rather than "
            "degrade to annotation-only behaviour."
        )
    schema = _aggregated_knowledge_record_schema()
    return validator_for(schema)(schema, format_checker=format_checker)


# Built once at import and reused; never rebuilt per record. Executed only via _schema_findings().
_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR = _build_schema_validator()


@dataclass(frozen=True, slots=True)
class AggregationInput:
    """One pre-existing Knowledge Record and its Source Registry entry."""

    knowledge_record: Mapping[str, Any]
    source_registry_entry: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class AggregationValidationReport:
    status: str
    validation_version: str
    findings: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class AggregatedKnowledgeArtifact:
    aggregation_record: dict[str, Any]
    constituent_validation_reports: tuple[KnowledgeValidationReport, ...]
    aggregation_validation: AggregationValidationReport


class AggregatedKnowledgeValidator:
    """Validate only the Aggregation Contract and provenance graph, not source meaning."""

    def validate(self, aggregation_record: Mapping[str, Any]) -> AggregationValidationReport:
        findings: list[str] = []
        findings.extend(_schema_findings(aggregation_record))
        for field in _CONTRACT_FIELDS:
            if field not in aggregation_record:
                findings.append(f"{field}: required")
        for field in sorted(set(aggregation_record) - set(_CONTRACT_FIELDS)):
            findings.append(f"{field}: is not an Aggregation Contract field")
        if aggregation_record.get("contract_version") != AGGREGATION_CONTRACT_VERSION:
            findings.append("contract_version: incompatible")
        if not isinstance(aggregation_record.get("version"), str) or not _SEMVER.fullmatch(aggregation_record["version"]):
            findings.append("version: must be semantic version")
        if not isinstance(aggregation_record.get("content_hash"), str) or not _HASH.fullmatch(aggregation_record["content_hash"]):
            findings.append("content_hash: must be a SHA-256 hexadecimal hash")
        references = aggregation_record.get("knowledge_references")
        sources = aggregation_record.get("source_registry_references")
        if not isinstance(references, list) or len(references) < 2:
            findings.append("knowledge_references: requires at least two independent references")
        if not isinstance(sources, list) or len(sources) != len(references or []):
            findings.append("source_registry_references: one source reference is required for each Knowledge reference")
        if isinstance(references, list) and isinstance(sources, list) and len(references) == len(sources):
            for index, (record, source) in enumerate(zip(references, sources, strict=True)):
                if not isinstance(record, Mapping) or not isinstance(source, Mapping):
                    findings.append(f"reference[{index}]: must be an object")
                    continue
                if record.get("source_registry_id") != source.get("source_id"):
                    findings.append(f"reference[{index}]: source_registry_id mismatch")
                if record.get("source_registry_version") != source.get("version"):
                    findings.append(f"reference[{index}]: source_registry_version mismatch")
        findings.extend(_provenance_findings(aggregation_record.get("provenance"), references))
        findings.extend(_declaration_findings(aggregation_record, references))
        expected_hash = _hash(_hash_material(aggregation_record))
        if aggregation_record.get("content_hash") != expected_hash:
            findings.append("content_hash: does not match canonical reference graph")
        return AggregationValidationReport(
            status="valid" if not findings else "invalid",
            validation_version=AGGREGATION_VALIDATION_VERSION,
            findings=tuple(sorted(findings)),
        )


class KnowledgeAggregationEngine:
    """Build a reference graph; it never merges or interprets source Knowledge content."""

    def __init__(
        self,
        validator: KnowledgeValidationPipeline | None = None,
        aggregation_validator: AggregatedKnowledgeValidator | None = None,
    ) -> None:
        self._validator = validator or KnowledgeValidationPipeline()
        self._aggregation_validator = aggregation_validator or AggregatedKnowledgeValidator()

    def aggregate(
        self,
        inputs: Sequence[AggregationInput],
        generated_at: datetime,
        *,
        version: str = "1.0.0",
    ) -> AggregatedKnowledgeArtifact:
        if not isinstance(generated_at, datetime) or generated_at.tzinfo is None:
            raise ValidationError("generated_at must be a timezone-aware datetime")
        if not isinstance(inputs, Sequence) or isinstance(inputs, (str, bytes)) or len(inputs) < 2:
            raise ValidationError("aggregation requires at least two caller-provided Knowledge inputs")
        if not _SEMVER.fullmatch(version):
            raise ValidationError("version must be a semantic version")

        validated: list[tuple[AggregationInput, KnowledgeValidationReport]] = []
        for index, item in enumerate(inputs):
            if not isinstance(item, AggregationInput):
                raise ValidationError(f"inputs[{index}] must be AggregationInput")
            report = self._validator.validate(item.knowledge_record, item.source_registry_entry, generated_at)
            if report.overall_status is not KnowledgeValidationStatus.VALID:
                raise ContractError(f"inputs[{index}] failed ET-020 Knowledge Validation")
            validated.append((item, report))

        ordered = tuple(sorted(validated, key=lambda pair: _input_key(pair[0])))
        record = self._record(ordered, generated_at, version)
        report = self._aggregation_validator.validate(record)
        if report.status != "valid":
            raise ContractError("aggregation record failed Aggregation Contract validation")
        return AggregatedKnowledgeArtifact(record, tuple(item[1] for item in ordered), report)

    @staticmethod
    def _record(
        ordered: Sequence[tuple[AggregationInput, KnowledgeValidationReport]],
        generated_at: datetime,
        version: str,
    ) -> dict[str, Any]:
        knowledge_references: list[dict[str, Any]] = []
        source_references: list[dict[str, Any]] = []
        citation_references: list[dict[str, Any]] = []
        coverage_declarations: list[dict[str, Any]] = []
        gap_declarations: list[dict[str, Any]] = []
        validation_evidence: list[dict[str, Any]] = []

        for aggregation_input, validation in ordered:
            knowledge = aggregation_input.knowledge_record
            source = aggregation_input.source_registry_entry
            knowledge_id = str(knowledge["knowledge_id"])
            knowledge_references.append({
                "knowledge_id": knowledge_id,
                "knowledge_version": str(knowledge["version"]),
                "knowledge_content_hash": str(knowledge["content_hash"]),
                "source_registry_id": str(source["source_id"]),
                "source_registry_version": str(source["version"]),
                "knowledge_contract_version": str(knowledge["contract_version"]),
            })
            source_references.append({
                "source_id": str(source["source_id"]),
                "version": str(source["version"]),
                "canonical_locator": str(source["canonical_locator"]),
                "terms_reference": str(source["terms_reference"]),
                "source_metadata_hash": str(source["source_metadata_hash"]),
                "contract_version": str(source["contract_version"]),
            })
            citation_references.append({
                "knowledge_id": knowledge_id,
                "citations": deepcopy(list(knowledge["references"])),
            })
            coverage_declarations.append({"knowledge_id": knowledge_id, "coverage": deepcopy(list(knowledge["coverage"]))})
            gap_declarations.append({"knowledge_id": knowledge_id, "gaps": deepcopy(list(knowledge["gaps"]))})
            validation_evidence.append({
                "knowledge_id": knowledge_id,
                "source_registry_id": str(source["source_id"]),
                "validation_version": validation.validation_version,
                "overall_status": validation.overall_status.value,
            })

        record: dict[str, Any] = {
            "aggregation_id": "pending",
            "version": version,
            "generated_at": generated_at.isoformat(),
            "contract_version": AGGREGATION_CONTRACT_VERSION,
            "content_hash": "0" * 64,
            "knowledge_references": knowledge_references,
            "source_registry_references": source_references,
            "citation_references": citation_references,
            "coverage_declarations": coverage_declarations,
            "gap_declarations": gap_declarations,
            "provenance": {
                "aggregation_mode": "reference_graph_only",
                "content_modified": False,
                "duplicates_removed": False,
                "conflicts_resolved": False,
                "trust_decision_made": False,
                "constituent_validation": validation_evidence,
            },
        }
        digest = _hash(_hash_material(record))
        record["content_hash"] = digest
        record["aggregation_id"] = f"agg-knowledge-{digest[:20]}"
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


def _schema_findings(aggregation_record: Any) -> list[str]:
    """Structural and format findings from the fixed, pre-configured schema validator.

    Each finding names the failing location and the JSON Schema keyword that rejected it, so the
    text stays stable across library message wording. Results are de-duplicated and sorted, so the
    output never depends on the validator's iteration order. ET-027 S4 adds these findings
    alongside the existing Python checks; S5 removes the checks the schema already covers.
    """
    return sorted(
        {
            f"{_SCHEMA_FINDING_PREFIX}{_instance_path(error.absolute_path)}: {error.validator}"
            for error in _AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.iter_errors(aggregation_record)
        }
    )


def _input_key(item: AggregationInput) -> tuple[str, str, str, str, str]:
    knowledge = item.knowledge_record
    source = item.source_registry_entry
    return (
        str(knowledge.get("knowledge_id", "")),
        str(knowledge.get("version", "")),
        str(knowledge.get("content_hash", "")),
        str(source.get("source_id", "")),
        str(source.get("version", "")),
    )


def _edges(references: Any) -> list[tuple[str, str]] | None:
    """Reference-graph edges as (Knowledge id, Source Registry id); None when the graph is unusable."""
    if not isinstance(references, list) or not references:
        return None
    edges: list[tuple[str, str]] = []
    for reference in references:
        if not isinstance(reference, Mapping):
            return None
        edges.append((str(reference.get("knowledge_id")), str(reference.get("source_registry_id"))))
    return edges


def _provenance_findings(provenance: Any, references: Any) -> list[str]:
    if not isinstance(provenance, Mapping):
        return ["provenance: must be an object"]
    findings: list[str] = []
    if provenance.get("aggregation_mode") != "reference_graph_only":
        findings.append("provenance.aggregation_mode: must be reference_graph_only")
    for flag in _NON_ACTION_FLAGS:
        if provenance.get(flag) is not False:
            findings.append(f"provenance.{flag}: must be exactly False")
    evidence = provenance.get("constituent_validation")
    if not isinstance(evidence, list):
        return [*findings, "provenance.constituent_validation: must be an array"]
    edges = _edges(references)
    if edges is None or len(evidence) != len(edges):
        return [*findings, "provenance.constituent_validation: requires one entry for each Knowledge reference"]
    observed: list[tuple[str, str]] = []
    for index, item in enumerate(evidence):
        if not isinstance(item, Mapping):
            findings.append(f"provenance.constituent_validation[{index}]: must be an object")
            continue
        if item.get("overall_status") != KnowledgeValidationStatus.VALID.value:
            findings.append(f"provenance.constituent_validation[{index}]: constituent is not ET-020 valid")
        observed.append((str(item.get("knowledge_id")), str(item.get("source_registry_id"))))
    if len(observed) == len(edges) and sorted(observed) != sorted(edges):
        findings.append("provenance.constituent_validation: does not match the reference graph")
    return findings


def _declaration_findings(record: Mapping[str, Any], references: Any) -> list[str]:
    edges = _edges(references)
    expected = sorted(edge[0] for edge in edges) if edges is not None else None
    findings: list[str] = []
    for field in _RECORD_SCOPED_DECLARATIONS:
        entries = record.get(field)
        if not isinstance(entries, list):
            findings.append(f"{field}: must be an array")
            continue
        if expected is None or len(entries) != len(expected):
            findings.append(f"{field}: requires one declaration for each Knowledge reference")
            continue
        observed: list[str] = []
        for index, entry in enumerate(entries):
            if not isinstance(entry, Mapping):
                findings.append(f"{field}[{index}]: must be an object")
                continue
            observed.append(str(entry.get("knowledge_id")))
        if len(observed) == len(expected) and sorted(observed) != expected:
            findings.append(f"{field}: does not match the reference graph")
    return findings


def _hash_material(record: Mapping[str, Any]) -> dict[str, Any]:
    material = deepcopy(dict(record))
    material["aggregation_id"] = "pending"
    material["content_hash"] = "0" * 64
    return material


def _hash(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(encoded).hexdigest()
