from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import inspect
import json
from pathlib import Path
import socket
from typing import Mapping

import pytest

from war_pro.knowledge.aggregation import AggregatedKnowledgeValidator, AggregationInput, AggregationValidationReport, KnowledgeAggregationEngine
from war_pro.knowledge.historical import HistoricalDataAdapter, HistoricalMarketDataInput
from war_pro.knowledge.macro import MacroDataAdapter, MacroEconomicDataInput
from war_pro.research import ResearchBuilder, ResearchValidator
from war_pro.research import foundation
from war_pro.research.foundation import _hash, _hash_material
from war_pro.platform import ContractError


TIME = datetime(2026, 7, 20, 0, 0, tzinfo=timezone.utc)


def _aggregation() -> dict[str, object]:
    historical = HistoricalDataAdapter().transform(HistoricalMarketDataInput(
        symbol="2330", market="TWSE", observations=({"observed_at": "2026-07-18", "close": 1090.0},),
        knowledge_version="1.0.0", generated_at=TIME,
    ))
    macro = MacroDataAdapter().transform(MacroEconomicDataInput(
        source_id="ksrc-official-macro-cpi", source_name="Example Official Statistics", source_provider="Example Statistics Office",
        source_locator="https://example.test/macro/cpi", terms_reference="https://example.test/terms", source_version="1.0.0",
        indicator_name="Consumer Price Index", indicator_code="CPI", release_time=TIME, reference_period="2026-06",
        value={"index": 109.2}, unit="index", metadata={"frequency": "monthly"}, knowledge_version="1.0.0", generated_at=TIME,
    ))
    return KnowledgeAggregationEngine().aggregate((
        AggregationInput(historical.knowledge_record, historical.source_registry_entry),
        AggregationInput(macro.knowledge_record, macro.source_registry_entry),
    ), TIME).aggregation_record


def _record() -> dict:
    return deepcopy(ResearchBuilder().build(_aggregation(), TIME, metadata={"purpose": "review"}).research_record)


def _rehashed(record: dict) -> dict:
    """Recompute the canonical hash so a tampered record cannot fail on hash mismatch alone."""
    record["content_hash"] = _hash(_hash_material(record))
    return record


def _findings(record: dict) -> tuple[str, ...]:
    report = ResearchValidator().validate(record)
    assert report.status == "invalid"
    assert not [item for item in report.findings if item.startswith("content_hash")]
    return report.findings


def test_research_builder_preserves_aggregation_provenance() -> None:
    artifact = ResearchBuilder().build(_aggregation(), TIME, metadata={"purpose": "provenance"})
    record = artifact.research_record

    assert artifact.research_validation.status == "valid"
    assert len(record["knowledge_references"]) == 2
    assert len(record["source_registry_references"]) == 2
    assert record["aggregation_reference"]["contract_version"] == "war-pro/knowledge/aggregated-knowledge/1.0"
    assert record["aggregation_provenance"] == {
        "aggregation_mode": "reference_graph_only",
        "content_modified": False,
        "duplicates_removed": False,
        "conflicts_resolved": False,
        "trust_decision_made": False,
    }
    assert record["provenance"]["analysis_performed"] is False
    assert record["provenance"]["trust_decision_made"] is False


def test_research_builder_is_deterministic_for_reordered_metadata() -> None:
    aggregation = _aggregation()
    first = ResearchBuilder().build(aggregation, TIME, metadata={"a": 1, "b": 2})
    second = ResearchBuilder().build(aggregation, TIME, metadata={"b": 2, "a": 1})

    assert first.research_record == second.research_record
    assert first.research_record["content_hash"] == second.research_record["content_hash"]


def test_research_builder_does_not_mutate_aggregation_record() -> None:
    aggregation = _aggregation()
    before = deepcopy(aggregation)
    ResearchBuilder().build(aggregation, TIME)

    assert aggregation == before


def test_research_builder_copies_aggregation_provenance_without_aliasing() -> None:
    aggregation = _aggregation()
    record = ResearchBuilder().build(aggregation, TIME).research_record

    record["aggregation_provenance"]["content_modified"] = True

    assert aggregation["provenance"]["content_modified"] is False


class _AlwaysValidAggregationValidator:
    def validate(self, record: Mapping[str, object]) -> AggregationValidationReport:
        return AggregationValidationReport("valid", "test", ())


@pytest.mark.parametrize(
    ("field", "value"),
    (
        ("missing", None),
        ("aggregation_mode", "content_merge"),
        ("content_modified", True),
    ),
)
def test_research_builder_fails_closed_on_untrusted_aggregation_provenance(field: str, value: object) -> None:
    aggregation = _aggregation()
    if field == "missing":
        del aggregation["provenance"]["trust_decision_made"]
    else:
        aggregation["provenance"][field] = value

    with pytest.raises(ContractError):
        ResearchBuilder(aggregation_validator=_AlwaysValidAggregationValidator()).build(aggregation, TIME)


def test_research_builder_keeps_research_local_provenance_distinct() -> None:
    record = ResearchBuilder().build(_aggregation(), TIME).research_record

    assert record["aggregation_provenance"]["conflicts_resolved"] is False
    assert record["aggregation_provenance"]["trust_decision_made"] is False
    assert record["provenance"]["conflicts_resolved"] is False
    assert record["provenance"]["trust_decision_made"] is False


def test_s4_research_validator_accepts_transferred_aggregation_provenance() -> None:
    record = _record()

    report = ResearchValidator().validate(record)

    assert report.status == "valid"
    assert report.findings == ()
    assert record["aggregation_provenance"]["aggregation_mode"] == "reference_graph_only"


@pytest.mark.parametrize(
    ("mutation", "expected"),
    (
        ("missing", "schema:aggregation_provenance: required"),
        ("mode", "schema:aggregation_provenance.aggregation_mode: const"),
        ("flag", "schema:aggregation_provenance.content_modified: const"),
    ),
)
def test_s4_research_validator_rejects_tampered_transferred_provenance(mutation: str, expected: str) -> None:
    record = _record()
    if mutation == "missing":
        del record["aggregation_provenance"]["trust_decision_made"]
    elif mutation == "mode":
        record["aggregation_provenance"]["aggregation_mode"] = "content_merge"
    else:
        record["aggregation_provenance"]["content_modified"] = True

    findings = _findings(_rehashed(record))

    assert expected in findings
    assert [item for item in findings if item.startswith("content_hash")] == []


def test_s4_research_validator_rejects_missing_transferred_provenance_object() -> None:
    record = _record()
    del record["aggregation_provenance"]

    findings = _findings(_rehashed(record))

    assert "schema:<root>: required" in findings


def test_s4_transferred_provenance_findings_are_deterministic_and_hash_independent() -> None:
    record = _record()
    record["aggregation_provenance"]["trust_decision_made"] = "false"

    first = ResearchValidator().validate(_rehashed(deepcopy(record)))
    second = ResearchValidator().validate(_rehashed(deepcopy(record)))

    assert first == second
    assert first.status == "invalid"
    assert first.findings == tuple(sorted(first.findings))
    assert "schema:aggregation_provenance.trust_decision_made: const" in first.findings
    assert [item for item in first.findings if item.startswith("content_hash")] == []


@pytest.mark.parametrize("metadata", (None, {"purpose": "s5"}, {"nested": {"b": 2, "a": 1}}))
def test_s5_builder_compatibility_preserves_shape_provenance_and_aggregation(metadata: Mapping[str, object] | None) -> None:
    aggregation = _aggregation()
    before = deepcopy(aggregation)

    artifact = ResearchBuilder().build(aggregation, TIME, metadata=metadata)
    record = artifact.research_record

    assert artifact.research_validation.status == "valid"
    assert set(record) == {
        "research_id",
        "version",
        "status",
        "created_at",
        "contract_version",
        "content_hash",
        "aggregation_reference",
        "aggregation_provenance",
        "knowledge_references",
        "citation_references",
        "source_registry_references",
        "coverage_declarations",
        "gap_declarations",
        "metadata",
        "validation_evidence",
        "provenance",
    }
    assert record["aggregation_provenance"]["aggregation_mode"] == "reference_graph_only"
    assert record["provenance"]["research_mode"] == "reference_provenance_only"
    assert aggregation == before
    assert AggregatedKnowledgeValidator().validate(aggregation).status == "valid"


def test_research_builder_fails_closed_for_invalid_aggregation() -> None:
    aggregation = _aggregation()
    aggregation["content_hash"] = "invalid"

    with pytest.raises(ContractError):
        ResearchBuilder().build(aggregation, TIME)


def test_validator_rejects_upstream_aggregation_validation_that_is_not_valid() -> None:
    record = _record()
    record["validation_evidence"]["aggregation_validation_status"] = "invalid"

    assert "validation_evidence.aggregation_validation_status: must be valid" in _findings(_rehashed(record))


def test_validator_rejects_missing_or_mismatched_constituent_validation_evidence() -> None:
    missing = _record()
    missing["validation_evidence"] = {}

    findings = _findings(_rehashed(missing))
    assert "schema:validation_evidence: required" in findings
    for field in ("aggregation_validation_version", "aggregation_validation_status", "constituent_validation"):
        assert f"validation_evidence.{field}: required" not in findings

    not_an_object = _record()
    not_an_object["validation_evidence"] = "none"

    shape_findings = _findings(_rehashed(not_an_object))
    assert "schema:validation_evidence: type" in shape_findings
    assert "validation_evidence: must be an object" not in shape_findings

    emptied = _record()
    emptied["validation_evidence"]["constituent_validation"] = []

    assert (
        "validation_evidence.constituent_validation: does not match the retained Knowledge references"
        in _findings(_rehashed(emptied))
    )

    mismatched = _record()
    mismatched["validation_evidence"]["constituent_validation"][0]["knowledge_id"] = "knw-not-in-this-record"

    assert (
        "validation_evidence.constituent_validation: does not match the retained Knowledge references"
        in _findings(_rehashed(mismatched))
    )

    unvalidated = _record()
    unvalidated["validation_evidence"]["constituent_validation"][0]["overall_status"] = "incomplete"

    assert (
        "validation_evidence.constituent_validation[0]: constituent is not valid"
        in _findings(_rehashed(unvalidated))
    )


def test_validator_rejects_declarations_that_do_not_match_the_knowledge_references() -> None:
    rebound = _record()
    rebound["citation_references"][0]["knowledge_id"] = "knw-not-in-this-record"
    rebound["coverage_declarations"][1]["knowledge_id"] = rebound["coverage_declarations"][0]["knowledge_id"]

    findings = _findings(_rehashed(rebound))
    assert "citation_references: must retain one declaration per Knowledge reference" in findings
    assert "coverage_declarations: must retain one declaration per Knowledge reference" in findings

    dropped = _record()
    dropped["gap_declarations"].pop()

    dropped_findings = _findings(_rehashed(dropped))
    assert "gap_declarations: must retain one declaration per Knowledge reference" in dropped_findings
    assert "schema:gap_declarations: minItems" in dropped_findings

    resourced = _record()
    resourced["source_registry_references"][0]["source_id"] = "ksrc-not-in-this-record"

    assert (
        "source_registry_references: must retain one declaration per Knowledge reference"
        in _findings(_rehashed(resourced))
    )


def test_validator_rejects_undeclared_top_level_runtime_fields() -> None:
    record = _record()
    record["ranking_score"] = 0.91
    record["recommendation"] = "buy"

    findings = _findings(_rehashed(record))
    assert "schema:<root>: additionalProperties" in findings
    assert "ranking_score: is not a Research Record field" not in findings
    assert "recommendation: is not a Research Record field" not in findings


def test_validator_rejects_an_incomplete_aggregation_reference() -> None:
    record = _record()
    del record["aggregation_reference"]["aggregation_id"]
    record["aggregation_reference"]["version"] = "v1"

    findings = _findings(_rehashed(record))
    assert "schema:aggregation_reference: required" in findings
    assert "aggregation_reference.aggregation_id: required" in findings
    assert "aggregation_reference.version: must be semantic version" in findings

    not_an_object = _record()
    not_an_object["aggregation_reference"] = "agg-knowledge-0000000000000000000"

    shape_findings = _findings(_rehashed(not_an_object))
    assert "schema:aggregation_reference: type" in shape_findings
    assert "aggregation_reference: must be an object" not in shape_findings


def test_validator_accepts_an_untampered_research_record() -> None:
    report = ResearchValidator().validate(_record())

    assert report.status == "valid"
    assert report.findings == ()


def test_s3_schema_path_is_closed_and_derived_from_the_package() -> None:
    expected = Path(foundation.__file__).resolve().parents[2] / "schemas" / "research" / "research_record.schema.json"

    assert list(foundation._SCHEMA_PATHS) == ["research_record"]
    assert foundation._SCHEMA_PATHS["research_record"] == expected
    assert expected.is_file()

    with pytest.raises(TypeError):
        foundation._SCHEMA_PATHS["anything_else"] = expected


def test_s3_schema_is_loaded_once_and_reused() -> None:
    first = foundation._research_record_schema()
    second = foundation._research_record_schema()

    assert first is second
    assert first is foundation._RESEARCH_RECORD_SCHEMA
    assert first["$id"] == "war-pro/research/research-record/1.0"


def test_s3_validation_never_re_reads_the_schema_file(monkeypatch: pytest.MonkeyPatch) -> None:
    reads: list[str] = []
    original = Path.read_text

    def counting_read_text(self: Path, *args: object, **kwargs: object) -> str:
        reads.append(str(self))
        return original(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "read_text", counting_read_text)

    record = _record()
    for _ in range(3):
        assert ResearchValidator().validate(record).status == "valid"
    ResearchBuilder().build(_aggregation(), TIME)

    assert reads == []


def test_s3_no_public_interface_can_supply_or_select_a_schema() -> None:
    from war_pro import research

    for callable_under_test in (ResearchBuilder.__init__, ResearchBuilder.build, ResearchValidator.validate):
        names = list(inspect.signature(callable_under_test).parameters)
        assert not [name for name in names if "schema" in name.lower()]

    assert research.__all__ == [
        "ResearchBuilder",
        "ResearchRecordArtifact",
        "ResearchValidationReport",
        "ResearchValidator",
    ]
    assert not [name for name in dir(research) if "schema" in name.lower()]


def test_s3_schema_accessor_is_not_called_directly_during_validation(monkeypatch: pytest.MonkeyPatch) -> None:
    # Validation runs the schema through the module-level validator built in S4. It never calls the
    # S3 accessor directly, so it never re-reads the schema per record.
    def fail_if_called() -> Mapping[str, object]:
        raise AssertionError(
            "validation runs the schema through the S4 module-level validator; it must not call the "
            "S3 accessor directly, and must not re-read the schema per record"
        )

    monkeypatch.setattr(foundation, "_research_record_schema", fail_if_called)

    report = ResearchValidator().validate(_record())

    assert report.status == "valid"
    assert report.findings == ()


def test_s3_valid_records_pass_and_undeclared_fields_are_rejected() -> None:
    valid = ResearchValidator().validate(_record())
    assert valid.status == "valid" and valid.findings == ()

    tampered = _record()
    tampered["ranking_score"] = 0.91

    assert "schema:<root>: additionalProperties" in _findings(_rehashed(tampered))


def test_s4_format_checker_is_attached_to_the_fixed_schema_validator() -> None:
    validator = foundation._RESEARCH_RECORD_SCHEMA_VALIDATOR

    assert validator.format_checker is not None
    assert "date-time" in validator.format_checker.checkers
    assert validator.schema is foundation._research_record_schema()
    assert foundation._REQUIRED_FORMAT_CHECKERS == ("date-time",)


def test_s4_schema_validator_accepts_a_valid_created_at() -> None:
    record = _record()

    assert list(foundation._RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors(record)) == []


def test_s4_schema_validator_rejects_an_invalid_created_at() -> None:
    record = _rehashed({**_record(), "created_at": "not-a-timestamp"})

    errors = list(foundation._RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors(record))

    assert [e for e in errors if e.validator == "format" and list(e.absolute_path) == ["created_at"]]


def test_s4_builder_fails_closed_when_the_date_time_checker_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    class _CheckerWithoutDateTime:
        checkers = {"email": object()}

    monkeypatch.setattr(foundation, "FormatChecker", lambda: _CheckerWithoutDateTime())

    with pytest.raises(ContractError) as excinfo:
        foundation._build_schema_validator()

    assert "date-time" in str(excinfo.value)
    assert "annotation-only" in str(excinfo.value)


def test_s4_schema_validator_is_module_level_and_not_rebuilt(monkeypatch: pytest.MonkeyPatch) -> None:
    builds = []
    original = foundation._build_schema_validator

    def counting_build() -> object:
        builds.append(1)
        return original()

    monkeypatch.setattr(foundation, "_build_schema_validator", counting_build)

    record = _record()
    for _ in range(3):
        assert ResearchValidator().validate(record).status == "valid"
    ResearchBuilder().build(_aggregation(), TIME)

    assert builds == []


def test_s5_valid_record_stays_valid_and_raises_no_schema_finding() -> None:
    report = ResearchValidator().validate(_record())

    assert report.status == "valid"
    assert report.findings == ()
    assert report.validation_version == foundation.RESEARCH_VALIDATION_VERSION


def test_s5_invalid_date_time_produces_a_schema_format_finding() -> None:
    record = _rehashed({**_record(), "created_at": "not-a-timestamp"})

    findings = _findings(record)

    assert "schema:created_at: format" in findings


def test_s5_non_format_schema_violations_produce_schema_findings() -> None:
    bad_identifier = _rehashed({**_record(), "research_id": "NOT-A-RESEARCH-ID"})
    assert "schema:research_id: pattern" in _findings(bad_identifier)

    bad_metadata = _rehashed({**_record(), "metadata": "free text"})
    assert "schema:metadata: type" in _findings(bad_metadata)

    undeclared = _rehashed({**_record(), "ranking_score": 0.91})
    assert "schema:<root>: additionalProperties" in _findings(undeclared)


def test_s5_req_11803_checks_remain_python_only_and_effective() -> None:
    record = _record()
    record["aggregation_reference"]["version"] = "v1"
    record["aggregation_reference"]["aggregation_id"] = "   "

    findings = _findings(_rehashed(record))

    assert "aggregation_reference.version: must be semantic version" in findings
    assert "aggregation_reference.aggregation_id: required" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_schema_validator_is_executed_without_re_reading_or_rebuilding(monkeypatch: pytest.MonkeyPatch) -> None:
    # Built before patching: ResearchBuilder validates internally, and that call would otherwise
    # be counted here as well.
    record = _record()

    reads: list[str] = []
    builds: list[int] = []
    original_read_text = Path.read_text
    original_build = foundation._build_schema_validator
    real_validator = foundation._RESEARCH_RECORD_SCHEMA_VALIDATOR

    class _RecordingValidator:
        def __init__(self) -> None:
            self.calls = 0

        def iter_errors(self, instance: object) -> object:
            self.calls += 1
            return real_validator.iter_errors(instance)

    recording = _RecordingValidator()

    def counting_read_text(self: Path, *args: object, **kwargs: object) -> str:
        reads.append(str(self))
        return original_read_text(self, *args, **kwargs)  # type: ignore[arg-type]

    def counting_build() -> object:
        builds.append(1)
        return original_build()

    monkeypatch.setattr(foundation, "_RESEARCH_RECORD_SCHEMA_VALIDATOR", recording)
    monkeypatch.setattr(foundation, "_build_schema_validator", counting_build)
    monkeypatch.setattr(Path, "read_text", counting_read_text)

    for _ in range(3):
        assert ResearchValidator().validate(record).status == "valid"

    assert recording.calls == 3
    assert reads == []
    assert builds == []


def test_s5_schema_findings_are_sorted_and_reproducible() -> None:
    record = _record()
    record["ranking_score"] = 0.91
    record["created_at"] = "not-a-timestamp"
    _rehashed(record)

    runs = [ResearchValidator().validate(record).findings for _ in range(5)]

    assert all(run == runs[0] for run in runs)
    assert list(runs[0]) == sorted(runs[0])
    schema_findings = [item for item in runs[0] if item.startswith("schema:")]
    assert schema_findings == ["schema:<root>: additionalProperties", "schema:created_at: format"]


_S6_REMOVED = (
    ("contract_version", "war-pro/other/1.0", "schema:contract_version: const", "contract_version: incompatible"),
    ("status", "draft", "schema:status: const", "status: must be validated"),
    ("version", "v1", "schema:version: pattern", "version: must be semantic version"),
)


@pytest.mark.parametrize("field,value,schema_finding,removed_finding", _S6_REMOVED)
def test_s6_removed_root_checks_are_still_rejected_by_the_schema(
    field: str, value: object, schema_finding: str, removed_finding: str
) -> None:
    record = _record()
    record[field] = value
    _rehashed(record)

    findings = _findings(record)

    assert schema_finding in findings
    assert removed_finding not in findings


def test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema() -> None:
    # A malformed content_hash cannot be canonically correct at the same time, because the canonical
    # hash is always 64 hexadecimal characters. The removed format check was therefore never
    # independently observable, and the record is rejected on both grounds.
    record = _record()
    record["content_hash"] = "not-a-hash"

    report = ResearchValidator().validate(record)

    assert report.status == "invalid"
    assert "schema:content_hash: pattern" in report.findings
    assert "content_hash: must be a SHA-256 hexadecimal hash" not in report.findings
    assert "content_hash: does not match canonical Research Record material" in report.findings


def test_s6_removed_knowledge_references_check_is_still_rejected_by_the_schema() -> None:
    record = _record()
    record["knowledge_references"] = record["knowledge_references"][:1]

    findings = _findings(_rehashed(record))

    assert "schema:knowledge_references: minItems" in findings
    assert "knowledge_references: requires at least two records" not in findings


def test_s6_removed_provenance_checks_are_still_rejected_by_the_schema() -> None:
    wrong_mode = _record()
    wrong_mode["provenance"]["research_mode"] = "analysis"
    mode_findings = _findings(_rehashed(wrong_mode))
    assert "schema:provenance.research_mode: const" in mode_findings
    assert "provenance: must declare reference_provenance_only" not in mode_findings

    for flag in ("source_content_modified", "analysis_performed", "inference_performed", "conflicts_resolved", "trust_decision_made"):
        record = _record()
        record["provenance"][flag] = True
        findings = _findings(_rehashed(record))
        assert f"schema:provenance.{flag}: const" in findings
        assert "provenance: forbidden research intelligence action declared" not in findings


def test_s6_schema_const_rejects_falsey_lookalikes_the_removed_python_check_caught() -> None:
    for value in (0, "false", None, []):
        record = _record()
        record["provenance"]["analysis_performed"] = value

        assert "schema:provenance.analysis_performed: const" in _findings(_rehashed(record))


def test_s6_removed_aggregation_reference_checks_are_still_rejected_by_the_schema() -> None:
    wrong_contract = _record()
    wrong_contract["aggregation_reference"]["contract_version"] = "war-pro/other/1.0"
    contract_findings = _findings(_rehashed(wrong_contract))
    assert "schema:aggregation_reference.contract_version: const" in contract_findings
    assert "aggregation_reference.contract_version: incompatible" not in contract_findings

    bad_hash = _record()
    bad_hash["aggregation_reference"]["content_hash"] = "not-a-hash"
    hash_findings = _findings(_rehashed(bad_hash))
    assert "schema:aggregation_reference.content_hash: pattern" in hash_findings
    assert "aggregation_reference.content_hash: invalid" not in hash_findings


def test_s6_req_11803_checks_are_retained_and_not_replaced_by_the_schema() -> None:
    record = _record()
    record["aggregation_reference"]["version"] = "v1"
    record["aggregation_reference"]["aggregation_id"] = "   "

    findings = _findings(_rehashed(record))

    assert "aggregation_reference.version: must be semantic version" in findings
    assert "aggregation_reference.aggregation_id: required" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s6_retained_semantic_checks_still_fire_without_schema_help() -> None:
    hash_mismatch = _record()
    hash_mismatch["content_hash"] = _hash(_hash_material(_record())).replace("a", "b", 1)
    report = ResearchValidator().validate(hash_mismatch)
    assert report.status == "invalid"
    assert "content_hash: does not match canonical Research Record material" in report.findings

    evidence = _record()
    evidence["validation_evidence"]["aggregation_validation_status"] = "invalid"
    evidence_findings = _findings(_rehashed(evidence))
    assert "validation_evidence.aggregation_validation_status: must be valid" in evidence_findings
    assert [item for item in evidence_findings if item.startswith("schema:")] == []

    retention = _record()
    retention["coverage_declarations"][0]["knowledge_id"] = "knw-not-in-this-record"
    retention_findings = _findings(_rehashed(retention))
    assert "coverage_declarations: must retain one declaration per Knowledge reference" in retention_findings
    assert [item for item in retention_findings if item.startswith("schema:")] == []


def test_s6_missing_required_fields_are_enforced_only_by_the_schema() -> None:
    for field in ("metadata", "validation_evidence", "provenance", "research_id"):
        record = _record()
        del record[field]
        _rehashed(record)

        report = ResearchValidator().validate(record)

        assert report.status == "invalid"
        assert "schema:<root>: required" in report.findings
        assert f"{field}: required" not in report.findings


def test_s6_no_python_required_or_unknown_field_structure_findings_remain() -> None:
    record = _record()
    del record["metadata"]
    record["ranking_score"] = 0.91
    _rehashed(record)

    findings = ResearchValidator().validate(record).findings

    assert "schema:<root>: required" in findings
    assert "schema:<root>: additionalProperties" in findings

    python_findings = [item for item in findings if not item.startswith("schema:")]
    assert [item for item in python_findings if item.endswith(": required")] == []
    assert [item for item in python_findings if "is not a Research Record field" in item] == []


def test_s6_no_field_whitelist_remains_in_the_module() -> None:
    assert not hasattr(foundation, "_CONTRACT_FIELDS")
    assert not hasattr(foundation, "_VALIDATION_EVIDENCE_FIELDS")


def test_s6_mapping_guards_do_not_emit_duplicate_structure_findings() -> None:
    assert foundation._aggregation_reference_findings("not a mapping") == []
    assert foundation._validation_evidence_findings("not a mapping", []) == []


def test_s6_canonical_hash_remains_an_independent_python_protection() -> None:
    record = _record()
    record["metadata"] = {"purpose": "tampered after hashing"}

    report = ResearchValidator().validate(record)

    assert report.status == "invalid"
    assert "content_hash: does not match canonical Research Record material" in report.findings
    assert [item for item in report.findings if item.startswith("schema:")] == []


def test_s6_valid_fixtures_still_pass_after_removals() -> None:
    report = ResearchValidator().validate(_record())
    assert report.status == "valid"
    assert report.findings == ()

    artifact = ResearchBuilder().build(_aggregation(), TIME, metadata={"purpose": "s6"})
    assert artifact.research_validation.status == "valid"
    assert artifact.research_validation.findings == ()


def test_s7_provenance_missing_member_is_rejected_by_the_schema() -> None:
    record = _record()
    del record["provenance"]["source_content_modified"]

    findings = _findings(_rehashed(record))

    assert "schema:provenance: required" in findings


_S7_MIN_ITEMS_COLLECTIONS = ("citation_references", "source_registry_references", "coverage_declarations")


@pytest.mark.parametrize("field", _S7_MIN_ITEMS_COLLECTIONS)
def test_s7_record_scoped_collections_enforce_minimum_two_items(field: str) -> None:
    record = _record()
    record[field] = record[field][:1]

    findings = _findings(_rehashed(record))

    assert f"schema:{field}: minItems" in findings


def test_s7_content_hash_pattern_is_independently_provable_at_the_schema_validator_level() -> None:
    """A malformed `content_hash` can never equal the canonical SHA-256 digest, so the schema
    `pattern` finding and the Python canonical-hash finding always fire together through the formal
    `ResearchValidator.validate()` path (see
    `test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema`); the two cannot be
    observed in isolation there. This calls the module-level schema validator directly, bypassing
    canonical recomputation, to prove the `pattern` keyword is independently effective on its own.
    """
    record = _record()
    record["content_hash"] = "not-a-hash"

    errors = list(foundation._RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors(record))

    matches = [e for e in errors if e.validator == "pattern" and list(e.absolute_path) == ["content_hash"]]
    assert len(matches) == 1


def test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords() -> None:
    schema = json.loads(Path("schemas/research/research_record.schema.json").read_text(encoding="utf-8"))
    forbidden = ("$ref", "$dynamicRef", "$recursiveRef", "$dynamicAnchor", "$recursiveAnchor")

    def scan(node: object) -> list[str]:
        hits: list[str] = []
        if isinstance(node, dict):
            hits.extend(key for key in node if key in forbidden)
            for value in node.values():
                hits.extend(scan(value))
        elif isinstance(node, list):
            for item in node:
                hits.extend(scan(item))
        return hits

    assert scan(schema) == []


def test_s7_validation_and_build_perform_no_network_io(monkeypatch: pytest.MonkeyPatch) -> None:
    def blocked(*args: object, **kwargs: object) -> None:
        raise AssertionError("network socket construction attempted during validation or build")

    monkeypatch.setattr(socket, "socket", blocked)

    record = _record()
    assert ResearchValidator().validate(record).status == "valid"

    invalid = _rehashed({**_record(), "created_at": "not-a-timestamp"})
    assert ResearchValidator().validate(invalid).status == "invalid"

    artifact = ResearchBuilder().build(_aggregation(), TIME, metadata={"purpose": "s7-network-proof"})
    assert artifact.research_validation.status == "valid"


def test_research_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/research/research_record.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/research/research-record/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["provenance"]["properties"]["analysis_performed"]["const"] is False
