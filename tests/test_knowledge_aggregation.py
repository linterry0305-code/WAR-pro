from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import inspect
import json
from pathlib import Path
import re
import socket
from typing import Mapping

import pytest

from war_pro.knowledge import aggregation
from war_pro.knowledge.aggregation import (
    AggregatedKnowledgeValidator,
    AggregationInput,
    KnowledgeAggregationEngine,
    _hash,
    _hash_material,
)
from war_pro.knowledge.historical import HistoricalDataAdapter, HistoricalMarketDataInput
from war_pro.knowledge.macro import MacroDataAdapter, MacroEconomicDataInput
from war_pro.knowledge.news import NewsDataAdapter, OfficialNewsInput
from war_pro.platform import ContractError
import war_pro.knowledge as knowledge_package


TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def _inputs() -> tuple[AggregationInput, ...]:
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
    news = NewsDataAdapter().transform(OfficialNewsInput(
        source_id="ksrc-official-newsroom", source_name="Example Official Newsroom", publisher="Example Public Organization",
        source_locator="https://example.test/news", terms_reference="https://example.test/terms", source_version="1.0.0",
        headline="Official release title", publication_time=TIME, language="en", category="official_release",
        original_content="Original news content.", metadata={"region": "TW"}, knowledge_version="1.0.0", generated_at=TIME,
    ))
    return (
        AggregationInput(historical.knowledge_record, historical.source_registry_entry),
        AggregationInput(macro.knowledge_record, macro.source_registry_entry),
        AggregationInput(news.knowledge_record, news.source_registry_entry),
    )


def _valid_record() -> dict:
    return deepcopy(KnowledgeAggregationEngine().aggregate(_inputs(), TIME).aggregation_record)


def _rehashed(record: dict) -> dict:
    """Recompute the canonical hash so a tampered record cannot fail on hash mismatch alone."""
    record["content_hash"] = _hash(_hash_material(record))
    return record


def _findings(record: dict) -> tuple[str, ...]:
    report = AggregatedKnowledgeValidator().validate(record)
    assert report.status == "invalid"
    assert not [item for item in report.findings if item.startswith("content_hash")]
    return report.findings


def test_aggregation_preserves_all_independent_reference_graph_edges() -> None:
    artifact = KnowledgeAggregationEngine().aggregate(_inputs(), TIME)
    record = artifact.aggregation_record

    assert artifact.aggregation_validation.status == "valid"
    assert len(record["knowledge_references"]) == 3
    assert len(record["source_registry_references"]) == 3
    assert len(record["citation_references"]) == 3
    assert record["provenance"]["content_modified"] is False
    assert record["provenance"]["conflicts_resolved"] is False
    assert record["provenance"]["trust_decision_made"] is False


def test_aggregation_is_deterministic_for_reordered_inputs() -> None:
    inputs = _inputs()
    first = KnowledgeAggregationEngine().aggregate(inputs, TIME)
    second = KnowledgeAggregationEngine().aggregate(tuple(reversed(inputs)), TIME)

    assert first.aggregation_record == second.aggregation_record
    assert first.aggregation_record["content_hash"] == second.aggregation_record["content_hash"]


def test_aggregation_does_not_mutate_constituent_knowledge_records() -> None:
    inputs = _inputs()
    before = deepcopy(inputs[0].knowledge_record)
    KnowledgeAggregationEngine().aggregate(inputs, TIME)

    assert inputs[0].knowledge_record == before


def test_aggregation_fails_closed_when_a_constituent_fails_et020_validation() -> None:
    inputs = list(_inputs())
    invalid = deepcopy(dict(inputs[0].knowledge_record))
    invalid["content_hash"] = "not-a-hash"
    inputs[0] = AggregationInput(invalid, inputs[0].source_registry_entry)

    with pytest.raises(ContractError):
        KnowledgeAggregationEngine().aggregate(tuple(inputs), TIME)


def test_validator_rejects_content_merge_provenance() -> None:
    # `aggregation_mode` and the four non-action flags are enforced by the schema's `const`
    # keyword since ET-027 S5; the Python checks that used to duplicate them were removed.
    record = _valid_record()
    record["provenance"]["aggregation_mode"] = "content_merge"
    record["provenance"]["content_modified"] = True
    record["provenance"]["duplicates_removed"] = True
    record["provenance"]["conflicts_resolved"] = True
    record["provenance"]["trust_decision_made"] = True

    findings = _findings(_rehashed(record))

    assert "schema:provenance.aggregation_mode: const" in findings
    for flag in ("content_modified", "duplicates_removed", "conflicts_resolved", "trust_decision_made"):
        assert f"schema:provenance.{flag}: const" in findings


def test_validator_rejects_falsy_lookalike_non_action_flags() -> None:
    # REQ-11908 requires measured falsy-lookalike proof, not truthiness inference: 0, "0", "false",
    # "False", None, and True must all be rejected by the schema's `const: false`, exactly as the
    # removed Python `is not False` check used to reject them.
    for lookalike in (0, "0", "false", "False", None, True, 1):
        record = _valid_record()
        record["provenance"]["content_modified"] = lookalike

        findings = _findings(_rehashed(record))

        assert "schema:provenance.content_modified: const" in findings, lookalike


def test_validator_rejects_emptied_record_scoped_declarations() -> None:
    record = _valid_record()
    record["citation_references"] = []
    record["coverage_declarations"] = []
    record["gap_declarations"] = []

    findings = _findings(_rehashed(record))

    for field in ("citation_references", "coverage_declarations", "gap_declarations"):
        assert f"{field}: requires one declaration for each Knowledge reference" in findings


def test_validator_rejects_declarations_bound_to_an_unknown_knowledge_record() -> None:
    record = _valid_record()
    record["coverage_declarations"][0]["knowledge_id"] = "knw-not-in-this-graph"
    record["gap_declarations"][1]["knowledge_id"] = record["gap_declarations"][0]["knowledge_id"]

    findings = _findings(_rehashed(record))

    assert "coverage_declarations: does not match the reference graph" in findings
    assert "gap_declarations: does not match the reference graph" in findings


def test_validator_rejects_undeclared_top_level_runtime_field() -> None:
    # `additionalProperties: false` is enforced by the schema since ET-027 S5; the Python
    # whitelist check that used to duplicate it was removed.
    record = _valid_record()
    record["ranking_score"] = 0.87

    findings = _findings(_rehashed(record))

    assert "schema:<root>: additionalProperties" in findings
    assert "ranking_score: is not an Aggregation Contract field" not in findings


def test_validator_rejects_constituent_validation_inconsistent_with_reference_graph() -> None:
    record = _valid_record()
    record["provenance"]["constituent_validation"][0]["knowledge_id"] = "knw-not-in-this-graph"

    assert "provenance.constituent_validation: does not match the reference graph" in _findings(_rehashed(record))

    dropped = _valid_record()
    dropped["provenance"]["constituent_validation"].pop()

    assert (
        "provenance.constituent_validation: requires one entry for each Knowledge reference"
        in _findings(_rehashed(dropped))
    )

    unvalidated = _valid_record()
    unvalidated["provenance"]["constituent_validation"][0]["overall_status"] = "incomplete"

    assert (
        "provenance.constituent_validation[0]: constituent is not ET-020 valid"
        in _findings(_rehashed(unvalidated))
    )


def test_validator_accepts_an_untampered_aggregation_record() -> None:
    report = AggregatedKnowledgeValidator().validate(_valid_record())

    assert report.status == "valid"
    assert report.findings == ()


def test_aggregation_contract_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/knowledge/aggregated_knowledge_record.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/knowledge/aggregated-knowledge/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["knowledge_references"]["minItems"] == 2
    assert schema["$defs"]["provenance"]["properties"]["conflicts_resolved"]["const"] is False


def test_s2_schema_path_is_closed_and_derived_from_the_package() -> None:
    expected = Path(aggregation.__file__).resolve().parents[2] / "schemas" / "knowledge" / "aggregated_knowledge_record.schema.json"

    assert list(aggregation._SCHEMA_PATHS) == ["aggregated_knowledge_record"]
    assert aggregation._SCHEMA_PATHS["aggregated_knowledge_record"] == expected
    assert expected.is_file()

    with pytest.raises(TypeError):
        aggregation._SCHEMA_PATHS["anything_else"] = expected


def test_s2_schema_is_loaded_once_and_reused() -> None:
    first = aggregation._aggregated_knowledge_record_schema()
    second = aggregation._aggregated_knowledge_record_schema()

    assert first is second
    assert first is aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA
    assert first["$id"] == "war-pro/knowledge/aggregated-knowledge/1.0"


def test_s2_validation_never_re_reads_the_schema_file(monkeypatch: pytest.MonkeyPatch) -> None:
    reads: list[str] = []
    original = Path.read_text

    def counting_read_text(self: Path, *args: object, **kwargs: object) -> str:
        reads.append(str(self))
        return original(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "read_text", counting_read_text)

    record = _valid_record()
    for _ in range(3):
        assert AggregatedKnowledgeValidator().validate(record).status == "valid"
    KnowledgeAggregationEngine().aggregate(_inputs(), TIME)

    assert reads == []


def test_s2_no_public_interface_can_supply_or_select_a_schema() -> None:
    for callable_under_test in (KnowledgeAggregationEngine.__init__, KnowledgeAggregationEngine.aggregate, AggregatedKnowledgeValidator.validate):
        names = list(inspect.signature(callable_under_test).parameters)
        assert not [name for name in names if "schema" in name.lower()]

    assert not [name for name in knowledge_package.__all__ if "schema" in name.lower()]


def test_s2_schema_accessor_is_not_called_directly_during_validation(monkeypatch: pytest.MonkeyPatch) -> None:
    # Validation does not use the schema at all yet (that is S4); the accessor must not be
    # called by validate() or aggregate() at S2 either.
    def fail_if_called() -> Mapping[str, object]:
        raise AssertionError(
            "no schema accessor call is authorized at S2; validate() and aggregate() must not "
            "call it, and no schema result reaches findings until S4"
        )

    monkeypatch.setattr(aggregation, "_aggregated_knowledge_record_schema", fail_if_called)

    report = AggregatedKnowledgeValidator().validate(_valid_record())

    assert report.status == "valid"
    assert report.findings == ()


def test_s2_schema_validator_can_be_constructed_from_the_fixed_schema() -> None:
    # Construction succeeding proves the schema loads safely and jsonschema accepts it as a
    # valid Draft 2020-12 document. It does not prove the six local $ref occurrences have been
    # resolved or traversed — jsonschema resolves $ref lazily against instance data, not eagerly
    # at construction. Full traversal and the no-network proof are S6.
    validator = aggregation._build_schema_validator()

    assert type(validator).__name__ == "Draft202012Validator"
    assert validator.schema is aggregation._aggregated_knowledge_record_schema()

    module_level = aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR
    assert type(module_level).__name__ == "Draft202012Validator"
    assert module_level.schema is aggregation._aggregated_knowledge_record_schema()


def test_s2_valid_records_pass_and_undeclared_fields_are_rejected() -> None:
    valid = AggregatedKnowledgeValidator().validate(_valid_record())
    assert valid.status == "valid" and valid.findings == ()

    tampered = _valid_record()
    tampered["ranking_score"] = 0.87

    # The undeclared-field rejection moved from a Python whitelist to the schema's
    # `additionalProperties: false` at ET-027 S5; see test_validator_rejects_undeclared_top_level_runtime_field.
    assert "schema:<root>: additionalProperties" in _findings(_rehashed(tampered))


def test_s3_format_checker_is_attached_to_the_fixed_schema_validator() -> None:
    validator = aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR

    assert validator.format_checker is not None
    assert "date-time" in validator.format_checker.checkers
    assert validator.schema is aggregation._aggregated_knowledge_record_schema()
    assert aggregation._REQUIRED_FORMAT_CHECKERS == ("date-time",)


def test_s3_schema_validator_can_still_be_constructed_from_the_fixed_schema() -> None:
    # Construction only, with the format checker attached; no record is validated against it.
    validator = aggregation._build_schema_validator()

    assert type(validator).__name__ == "Draft202012Validator"
    assert "date-time" in validator.format_checker.checkers
    assert validator.schema is aggregation._aggregated_knowledge_record_schema()


def test_s3_builder_fails_closed_when_the_date_time_checker_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    class _CheckerWithoutDateTime:
        checkers = {"email": object()}

    monkeypatch.setattr(aggregation, "FormatChecker", lambda: _CheckerWithoutDateTime())

    with pytest.raises(ContractError) as excinfo:
        aggregation._build_schema_validator()

    assert "date-time" in str(excinfo.value)
    assert "annotation-only" in str(excinfo.value)


def test_s3_format_checker_remains_attached_and_valid_records_still_pass() -> None:
    # This test asserted the S3 boundary (schema not yet reached from validate()) that S4 was
    # authorized to cross, then narrowed at S4 to a since-removed Python-only tampered-record
    # assertion. Narrowed again at S5: that assertion duplicated a check the schema now performs
    # (see test_validator_rejects_undeclared_top_level_runtime_field). What remains true from S3
    # is the format checker attachment and that valid records still pass.
    assert "date-time" in aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.format_checker.checkers

    valid = AggregatedKnowledgeValidator().validate(_valid_record())
    assert valid.status == "valid" and valid.findings == ()


def test_s3_no_public_interface_or_shape_changed() -> None:
    for callable_under_test in (KnowledgeAggregationEngine.__init__, KnowledgeAggregationEngine.aggregate, AggregatedKnowledgeValidator.validate):
        names = list(inspect.signature(callable_under_test).parameters)
        assert not [name for name in names if "schema" in name.lower()]

    assert not [name for name in knowledge_package.__all__ if "schema" in name.lower()]

    report = AggregatedKnowledgeValidator().validate(_valid_record())
    assert report.status == "valid"
    assert report.findings == ()


def test_s4_valid_record_stays_valid_and_raises_no_schema_finding() -> None:
    report = AggregatedKnowledgeValidator().validate(_valid_record())

    assert report.status == "valid"
    assert report.findings == ()
    assert report.validation_version == aggregation.AGGREGATION_VALIDATION_VERSION


def test_s4_invalid_date_time_produces_a_schema_format_finding() -> None:
    record = _valid_record()
    record["generated_at"] = "not-a-timestamp"

    findings = _findings(_rehashed(record))

    assert "schema:generated_at: format" in findings


def test_s4_non_format_schema_violations_produce_schema_findings() -> None:
    bad_id = _valid_record()
    bad_id["aggregation_id"] = "not-a-valid-aggregation-id"
    assert "schema:aggregation_id: pattern" in _findings(_rehashed(bad_id))

    missing_nested_required = _valid_record()
    del missing_nested_required["knowledge_references"][0]["knowledge_contract_version"]
    assert "schema:knowledge_references[0]: required" in _findings(_rehashed(missing_nested_required))

    bad_nested_const = _valid_record()
    bad_nested_const["source_registry_references"][0]["contract_version"] = "war-pro/other/1.0"
    assert "schema:source_registry_references[0].contract_version: const" in _findings(_rehashed(bad_nested_const))


def test_s4_existing_python_only_semantic_checks_remain_effective_with_zero_schema_findings() -> None:
    # The schema cannot express positional source-reference correspondence or constituent
    # ET-020 status semantics, so these violations must be caught by Python alone, with zero
    # schema findings, proving the schema does not (and cannot) cover them.
    source_mismatch = _valid_record()
    source_mismatch["source_registry_references"][0]["source_id"] = "ksrc-not-the-matching-source"
    findings = _findings(_rehashed(source_mismatch))
    assert "reference[0]: source_registry_id mismatch" in findings
    assert [item for item in findings if item.startswith("schema:")] == []

    constituent_invalid = _valid_record()
    constituent_invalid["provenance"]["constituent_validation"][0]["overall_status"] = "incomplete"
    constituent_findings = _findings(_rehashed(constituent_invalid))
    assert "provenance.constituent_validation[0]: constituent is not ET-020 valid" in constituent_findings
    assert [item for item in constituent_findings if item.startswith("schema:")] == []


def test_s4_schema_validator_is_executed_without_re_reading_or_rebuilding(monkeypatch: pytest.MonkeyPatch) -> None:
    record = _valid_record()

    reads: list[str] = []
    builds: list[int] = []
    original_read_text = Path.read_text
    original_build = aggregation._build_schema_validator
    real_validator = aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR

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

    monkeypatch.setattr(aggregation, "_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR", recording)
    monkeypatch.setattr(aggregation, "_build_schema_validator", counting_build)
    monkeypatch.setattr(Path, "read_text", counting_read_text)

    for _ in range(3):
        assert AggregatedKnowledgeValidator().validate(record).status == "valid"

    assert recording.calls == 3
    assert reads == []
    assert builds == []


def test_s4_schema_findings_are_sorted_and_reproducible() -> None:
    record = _valid_record()
    record["ranking_score"] = 0.87
    record["generated_at"] = "not-a-timestamp"
    _rehashed(record)

    runs = [AggregatedKnowledgeValidator().validate(record).findings for _ in range(5)]

    assert all(run == runs[0] for run in runs)
    assert list(runs[0]) == sorted(runs[0])
    schema_findings = [item for item in runs[0] if item.startswith("schema:")]
    assert schema_findings == ["schema:<root>: additionalProperties", "schema:generated_at: format"]


def test_s5_retained_semantic_helpers_still_invoked_and_superseded_checks_removed() -> None:
    # Supersedes test_s4_existing_python_validation_helpers_still_invoked: at S4 nothing could be
    # deleted, so `fullmatch` (powering the now-removed version/content_hash pattern checks) was
    # required to still be present. S5 removes exactly those checks, so this AST scan now asserts
    # the opposite for `fullmatch` while still requiring every helper with no schema equivalent.
    import ast
    import textwrap

    src = textwrap.dedent(inspect.getsource(AggregatedKnowledgeValidator.validate))
    tree = ast.parse(src)
    calls = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                calls.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                calls.add(node.func.attr)

    for required_call in ("_schema_findings", "_provenance_findings", "_declaration_findings", "_hash", "_hash_material"):
        assert required_call in calls, f"{required_call} was removed from validate(); it has no schema equivalent and must remain"

    assert "fullmatch" not in calls, (
        "fullmatch is still called in validate(); the schema-duplicated version/content_hash "
        "pattern checks it powered should have been removed at S5"
    )


# --- S5 removal matrix: measured equivalence evidence gathered before any removal -----------------
#
# | Fact                                                          | Result                                    |
# |----------------------------------------------------------------|-------------------------------------------|
# | Schema root `required` vs the former `_CONTRACT_FIELDS`        | Identical, 11 entries, same order          |
# | Schema `version` pattern vs the former `_SEMVER`                | Byte-identical pattern strings             |
# | Schema `content_hash` pattern vs the former `_HASH`             | Byte-identical                             |
# | Schema `contract_version` const vs `AGGREGATION_CONTRACT_VERSION` | Identical                               |
# | Schema `const: false` vs Python `is not False`                 | Agreed on all probed values: True, 0, "0", |
# |                                                                  | "false", "False", None, 1                  |
# | `knowledge_references`/`source_registry_references`/declaration | `type: array` + `minItems: 2`, matching     |
# | collections                                                     | the former type/minimum-length guards       |
# | `knowledge_reference`/`source_reference`/`citation_reference`/  | `type: object` on every `$defs` item schema, |
# | `coverage`/`gaps` `$defs`                                       | matching the former per-item "must be an    |
# |                                                                  | object" guards                              |
# | `provenance.constituent_validation`                             | `type: array, minItems: 2` only — **no**    |
# |                                                                  | `items` sub-schema, so per-item shape and    |
# |                                                                  | value rules have no schema equivalent        |
# | `source_registry_references` length vs `knowledge_references`  | Not expressible (only each array's own      |
# | length; positional `source_id`/`version` correspondence         | `minItems: 2` exists, no cross-field rule)   |


def test_s5_removed_root_required_check_is_still_rejected_by_the_schema() -> None:
    for field in ("aggregation_id", "provenance"):
        record = _valid_record()
        del record[field]

        findings = _findings(_rehashed(record))

        assert "schema:<root>: required" in findings
        assert f"{field}: required" not in findings


def test_s5_removed_contract_version_check_is_still_rejected_by_the_schema() -> None:
    record = _valid_record()
    record["contract_version"] = "war-pro/knowledge/other-contract/9.9"

    findings = _findings(_rehashed(record))

    assert "schema:contract_version: const" in findings
    assert "contract_version: incompatible" not in findings


def test_s5_removed_version_pattern_check_is_still_rejected_by_the_schema() -> None:
    record = _valid_record()
    record["version"] = "not-a-version"

    findings = _findings(_rehashed(record))

    assert "schema:version: pattern" in findings
    assert "version: must be semantic version" not in findings


def test_s5_removed_content_hash_pattern_check_is_still_rejected_by_the_schema() -> None:
    # A malformed content_hash can never equal the canonical SHA-256 digest, so the schema
    # `pattern` finding and the retained Python canonical-hash finding always fire together
    # through the formal validate() path; they cannot be observed in isolation here (see the
    # module-level validator test below for the isolated proof).
    record = _valid_record()
    record["content_hash"] = "not-a-hash"

    report = AggregatedKnowledgeValidator().validate(record)

    assert report.status == "invalid"
    assert "schema:content_hash: pattern" in report.findings
    assert "content_hash: must be a SHA-256 hexadecimal hash" not in report.findings
    assert "content_hash: does not match canonical reference graph" in report.findings


def test_s5_content_hash_pattern_keyword_independently_effective_via_module_level_validator() -> None:
    record = _valid_record()
    record["content_hash"] = "not-a-hash"

    errors = list(aggregation._AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.iter_errors(record))

    matches = [e for e in errors if e.validator == "pattern" and list(e.absolute_path) == ["content_hash"]]
    assert len(matches) == 1


def test_s5_removed_knowledge_references_minimum_check_is_still_rejected_by_the_schema() -> None:
    record = _valid_record()
    record["knowledge_references"] = record["knowledge_references"][:1]

    findings = _findings(_rehashed(record))

    assert "schema:knowledge_references: minItems" in findings
    assert "knowledge_references: requires at least two independent references" not in findings


def test_s5_removed_reference_item_shape_check_is_still_rejected_by_the_schema() -> None:
    knowledge_side = _valid_record()
    knowledge_side["knowledge_references"][0] = "not-an-object"

    findings = _findings(_rehashed(knowledge_side))

    assert "schema:knowledge_references[0]: type" in findings
    assert "reference[0]: must be an object" not in findings

    source_side = _valid_record()
    source_side["source_registry_references"][0] = "not-an-object"

    findings = _findings(_rehashed(source_side))

    assert "schema:source_registry_references[0]: type" in findings
    assert "reference[0]: must be an object" not in findings


def test_s5_removed_provenance_shape_check_is_still_rejected_by_the_schema() -> None:
    record = _valid_record()
    record["provenance"] = "not-an-object"

    findings = _findings(_rehashed(record))

    assert "schema:provenance: type" in findings
    assert "provenance: must be an object" not in findings


def test_s5_removed_constituent_validation_array_check_is_still_rejected_by_the_schema() -> None:
    record = _valid_record()
    record["provenance"]["constituent_validation"] = "not-a-list"

    findings = _findings(_rehashed(record))

    assert "schema:provenance.constituent_validation: type" in findings
    assert "provenance.constituent_validation: must be an array" not in findings


@pytest.mark.parametrize("field", ("citation_references", "coverage_declarations", "gap_declarations"))
def test_s5_removed_declaration_array_check_is_still_rejected_by_the_schema(field: str) -> None:
    record = _valid_record()
    record[field] = "not-a-list"

    findings = _findings(_rehashed(record))

    assert f"schema:{field}: type" in findings
    assert f"{field}: must be an array" not in findings


@pytest.mark.parametrize("field", ("citation_references", "coverage_declarations", "gap_declarations"))
def test_s5_removed_declaration_item_shape_check_is_still_rejected_by_the_schema(field: str) -> None:
    record = _valid_record()
    record[field][0] = "not-an-object"

    findings = _findings(_rehashed(record))

    assert f"schema:{field}[0]: type" in findings
    assert f"{field}[0]: must be an object" not in findings


# --- S5: the nine protected Python semantic checks, re-verified effective post-removal -----------


def test_s5_source_registry_reference_length_correspondence_remains_effective_with_zero_schema_findings() -> None:
    record = _valid_record()
    record["source_registry_references"].pop()

    findings = _findings(_rehashed(record))

    assert "source_registry_references: one source reference is required for each Knowledge reference" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_source_version_positional_correspondence_remains_effective_with_zero_schema_findings() -> None:
    # `source_id` positional correspondence is already proven zero-schema-findings by
    # test_s4_existing_python_only_semantic_checks_remain_effective_with_zero_schema_findings;
    # this covers the sibling `version` correspondence check with the same proof shape.
    record = _valid_record()
    record["source_registry_references"][0]["version"] = "9.9.9"

    findings = _findings(_rehashed(record))

    assert "reference[0]: source_registry_version mismatch" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_constituent_validation_length_correspondence_remains_effective_with_zero_schema_findings() -> None:
    record = _valid_record()
    record["provenance"]["constituent_validation"].pop()

    findings = _findings(_rehashed(record))

    assert "provenance.constituent_validation: requires one entry for each Knowledge reference" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_constituent_validation_multiset_correspondence_remains_effective_with_zero_schema_findings() -> None:
    record = _valid_record()
    record["provenance"]["constituent_validation"][0]["knowledge_id"] = "knw-not-in-this-graph"

    findings = _findings(_rehashed(record))

    assert "provenance.constituent_validation: does not match the reference graph" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


# `overall_status == valid` is already proven zero-schema-findings by
# test_s4_existing_python_only_semantic_checks_remain_effective_with_zero_schema_findings.


@pytest.mark.parametrize("field", ("citation_references", "coverage_declarations", "gap_declarations"))
def test_s5_declaration_length_correspondence_remains_effective_with_zero_schema_findings(field: str) -> None:
    record = _valid_record()
    record[field].pop()

    findings = _findings(_rehashed(record))

    assert f"{field}: requires one declaration for each Knowledge reference" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_declaration_knowledge_id_multiset_correspondence_remains_effective_with_zero_schema_findings() -> None:
    record = _valid_record()
    record["coverage_declarations"][0]["knowledge_id"] = "knw-not-in-this-graph"

    findings = _findings(_rehashed(record))

    assert "coverage_declarations: does not match the reference graph" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_canonical_content_hash_recomputation_remains_independent_and_effective() -> None:
    # Well-formed pattern (satisfies the schema), but not the canonical digest: proves this
    # protection is independent of, and not replaced by, the schema.
    record = _valid_record()
    record["content_hash"] = "b" * 64

    report = AggregatedKnowledgeValidator().validate(record)

    assert report.status == "invalid"
    assert report.findings == ("content_hash: does not match canonical reference graph",)


def test_s5_constituent_validation_item_shape_check_has_no_schema_equivalent_and_remains_effective() -> None:
    # The schema declares no `items` sub-schema for `constituent_validation` (confirmed above),
    # so this per-item shape guard has no schema equivalent and is retained beyond the eight named
    # REQ-11903 checks and canonical content_hash recomputation.
    record = _valid_record()
    record["provenance"]["constituent_validation"][0] = "not-an-object"

    findings = _findings(_rehashed(record))

    assert "provenance.constituent_validation[0]: must be an object" in findings
    assert [item for item in findings if item.startswith("schema:")] == []


def test_s5_valid_record_still_passes_with_no_findings_after_removal() -> None:
    report = AggregatedKnowledgeValidator().validate(_valid_record())

    assert report.status == "valid"
    assert report.findings == ()


# --- S6: full 35-constraint schema coverage matrix, local-$ref traversal, no-network proof --------
#
# The schema declares 35 non-`type` structural/format keyword occurrences (additionalProperties x7,
# required x7, pattern x5, const x8, minItems x7, format x1), each capable of independently raising
# a jsonschema ValidationError, plus 6 local `#/$defs/...` `$ref` occurrences and 33 `type`
# declarations (verified programmatically by walking the schema document). See the S6 coverage
# matrix in the ET-027 task document for the full 35-row table mapping each occurrence to its
# trigger, expected finding, and test.


@pytest.mark.parametrize(
    "field",
    ("knowledge_references", "source_registry_references", "citation_references", "coverage_declarations", "gap_declarations"),
)
def test_s6_nested_reference_additionalProperties_is_independently_rejected(field: str) -> None:
    record = _valid_record()
    record[field][0]["unexpected_extra_field"] = "x"

    findings = _findings(_rehashed(record))

    assert f"schema:{field}[0]: additionalProperties" in findings


def test_s6_provenance_additionalProperties_is_independently_rejected() -> None:
    record = _valid_record()
    record["provenance"]["unexpected_extra_field"] = "x"

    findings = _findings(_rehashed(record))

    assert "schema:provenance: additionalProperties" in findings


_LOCAL_REF_REQUIRED_TRIGGERS = (
    ("knowledge_references", 0, "knowledge_id", "knowledge_references[0]"),
    ("source_registry_references", 0, "source_id", "source_registry_references[0]"),
    ("citation_references", 0, "citations", "citation_references[0]"),
    ("coverage_declarations", 0, "coverage", "coverage_declarations[0]"),
    ("gap_declarations", 0, "gaps", "gap_declarations[0]"),
)


@pytest.mark.parametrize("field,index,missing_key,pointer", _LOCAL_REF_REQUIRED_TRIGGERS)
def test_s6_local_ref_is_resolved_and_executed_against_instance_data(field: str, index: int, missing_key: str, pointer: str) -> None:
    # Each `$ref` target's own `required` constraint only fires if jsonschema actually resolves and
    # executes that reference against the corresponding instance location — direct traversal proof
    # for five of the six local `#/$defs/...` references (the sixth, `provenance`, is proven below).
    # This also serves as the coverage-matrix evidence for each `$defs`' `required` keyword.
    record = _valid_record()
    del record[field][index][missing_key]

    findings = _findings(_rehashed(record))

    assert f"schema:{pointer}: required" in findings


def test_s6_provenance_ref_is_resolved_and_executed_against_instance_data() -> None:
    record = _valid_record()
    del record["provenance"]["aggregation_mode"]

    findings = _findings(_rehashed(record))

    assert "schema:provenance: required" in findings


def test_s6_knowledge_content_hash_pattern_is_independently_rejected() -> None:
    record = _valid_record()
    record["knowledge_references"][0]["knowledge_content_hash"] = "not-a-hash"

    findings = _findings(_rehashed(record))

    assert "schema:knowledge_references[0].knowledge_content_hash: pattern" in findings


def test_s6_source_metadata_hash_pattern_is_independently_rejected() -> None:
    record = _valid_record()
    record["source_registry_references"][0]["source_metadata_hash"] = "not-a-hash"

    findings = _findings(_rehashed(record))

    assert "schema:source_registry_references[0].source_metadata_hash: pattern" in findings


def test_s6_knowledge_contract_version_const_is_independently_rejected() -> None:
    record = _valid_record()
    record["knowledge_references"][0]["knowledge_contract_version"] = "war-pro/other-contract/9.9"

    findings = _findings(_rehashed(record))

    assert "schema:knowledge_references[0].knowledge_contract_version: const" in findings


@pytest.mark.parametrize(
    "field", ("source_registry_references", "citation_references", "coverage_declarations", "gap_declarations")
)
def test_s6_declaration_collection_minItems_is_independently_rejected(field: str) -> None:
    record = _valid_record()
    record[field] = record[field][:1]

    findings = _findings(_rehashed(record))

    assert f"schema:{field}: minItems" in findings


def test_s6_citations_minItems_is_independently_rejected() -> None:
    record = _valid_record()
    record["citation_references"][0]["citations"] = []

    findings = _findings(_rehashed(record))

    assert "schema:citation_references[0].citations: minItems" in findings


def test_s6_constituent_validation_minItems_is_independently_rejected() -> None:
    record = _valid_record()
    record["provenance"]["constituent_validation"] = record["provenance"]["constituent_validation"][:1]

    findings = _findings(_rehashed(record))

    assert "schema:provenance.constituent_validation: minItems" in findings


def test_s6_schema_declares_only_the_six_local_ref_targets_and_no_dynamic_reference_keywords() -> None:
    schema = json.loads(Path("schemas/knowledge/aggregated_knowledge_record.schema.json").read_text(encoding="utf-8"))
    forbidden = ("$dynamicRef", "$recursiveRef", "$dynamicAnchor", "$recursiveAnchor")
    refs: list[str] = []

    def scan(node: object) -> None:
        if isinstance(node, dict):
            for keyword in forbidden:
                assert keyword not in node, f"{keyword} present in schema"
            if "$ref" in node:
                refs.append(node["$ref"])
            for value in node.values():
                scan(value)
        elif isinstance(node, list):
            for item in node:
                scan(item)

    scan(schema)

    assert sorted(refs) == sorted(
        [
            "#/$defs/knowledge_reference",
            "#/$defs/source_reference",
            "#/$defs/citation_reference",
            "#/$defs/coverage",
            "#/$defs/gaps",
            "#/$defs/provenance",
        ]
    )
    assert all(re.fullmatch(r"#/\$defs/[A-Za-z_][A-Za-z0-9_]*", ref) for ref in refs)


def test_s6_validation_and_aggregation_perform_no_network_io(monkeypatch: pytest.MonkeyPatch) -> None:
    def blocked(*args: object, **kwargs: object) -> None:
        raise AssertionError("network socket construction attempted during validation or aggregation")

    monkeypatch.setattr(socket, "socket", blocked)

    valid_report = AggregatedKnowledgeValidator().validate(_valid_record())
    assert valid_report.status == "valid"

    invalid_record = _valid_record()
    invalid_record["generated_at"] = "not-a-timestamp"
    invalid_report = AggregatedKnowledgeValidator().validate(_rehashed(invalid_record))
    assert invalid_report.status == "invalid"

    artifact = KnowledgeAggregationEngine().aggregate(_inputs(), TIME)
    assert artifact.aggregation_validation.status == "valid"
