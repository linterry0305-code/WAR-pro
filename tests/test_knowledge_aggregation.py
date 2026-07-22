from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import inspect
import json
from pathlib import Path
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
    record = _valid_record()
    record["provenance"]["aggregation_mode"] = "content_merge"
    record["provenance"]["content_modified"] = True
    record["provenance"]["duplicates_removed"] = True
    record["provenance"]["conflicts_resolved"] = True
    record["provenance"]["trust_decision_made"] = True

    findings = _findings(_rehashed(record))

    assert "provenance.aggregation_mode: must be reference_graph_only" in findings
    for flag in ("content_modified", "duplicates_removed", "conflicts_resolved", "trust_decision_made"):
        assert f"provenance.{flag}: must be exactly False" in findings


def test_validator_rejects_truthy_lookalike_non_action_flags() -> None:
    record = _valid_record()
    record["provenance"]["content_modified"] = 0
    record["provenance"]["conflicts_resolved"] = "false"

    findings = _findings(_rehashed(record))

    assert "provenance.content_modified: must be exactly False" in findings
    assert "provenance.conflicts_resolved: must be exactly False" in findings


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
    record = _valid_record()
    record["ranking_score"] = 0.87

    findings = _findings(_rehashed(record))

    assert "ranking_score: is not an Aggregation Contract field" in findings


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

    assert "ranking_score: is not an Aggregation Contract field" in _findings(_rehashed(tampered))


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


def test_s3_validate_behaviour_is_unchanged_from_s2() -> None:
    valid = AggregatedKnowledgeValidator().validate(_valid_record())
    assert valid.status == "valid" and valid.findings == ()

    tampered = _valid_record()
    tampered["ranking_score"] = 0.87
    assert "ranking_score: is not an Aggregation Contract field" in _findings(_rehashed(tampered))

    # generated_at format is not yet checked through validate() — schema execution is S4. A
    # malformed generated_at must produce no new finding at all, proving the schema is still not
    # reached from the formal validation path.
    bad_format = _valid_record()
    bad_format["generated_at"] = "not-a-timestamp"
    report = AggregatedKnowledgeValidator().validate(_rehashed(bad_format))
    assert not [finding for finding in report.findings if "generated_at" in finding]


def test_s3_no_public_interface_or_shape_changed() -> None:
    for callable_under_test in (KnowledgeAggregationEngine.__init__, KnowledgeAggregationEngine.aggregate, AggregatedKnowledgeValidator.validate):
        names = list(inspect.signature(callable_under_test).parameters)
        assert not [name for name in names if "schema" in name.lower()]

    assert not [name for name in knowledge_package.__all__ if "schema" in name.lower()]

    report = AggregatedKnowledgeValidator().validate(_valid_record())
    assert report.status == "valid"
    assert report.findings == ()
