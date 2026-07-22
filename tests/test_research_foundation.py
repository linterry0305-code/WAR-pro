from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import inspect
import json
from pathlib import Path
from typing import Mapping

import pytest

from war_pro.knowledge.aggregation import AggregationInput, KnowledgeAggregationEngine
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
    for field in ("aggregation_validation_version", "aggregation_validation_status", "constituent_validation"):
        assert f"validation_evidence.{field}: required" in findings

    not_an_object = _record()
    not_an_object["validation_evidence"] = "none"

    assert "validation_evidence: must be an object" in _findings(_rehashed(not_an_object))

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

    assert "gap_declarations: must retain one declaration per Knowledge reference" in _findings(_rehashed(dropped))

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
    assert "ranking_score: is not a Research Record field" in findings
    assert "recommendation: is not a Research Record field" in findings


def test_validator_rejects_an_incomplete_aggregation_reference() -> None:
    record = _record()
    del record["aggregation_reference"]["aggregation_id"]
    record["aggregation_reference"]["version"] = "v1"

    findings = _findings(_rehashed(record))
    assert "aggregation_reference.aggregation_id: required" in findings
    assert "aggregation_reference.version: must be semantic version" in findings

    not_an_object = _record()
    not_an_object["aggregation_reference"] = "agg-knowledge-0000000000000000000"

    assert "aggregation_reference: must be an object" in _findings(_rehashed(not_an_object))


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


def test_s3_leaves_validation_outcomes_unchanged() -> None:
    valid = ResearchValidator().validate(_record())
    assert valid.status == "valid" and valid.findings == ()

    tampered = _record()
    tampered["ranking_score"] = 0.91

    assert "ranking_score: is not a Research Record field" in _findings(_rehashed(tampered))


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


def test_research_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/research/research_record.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/research/research-record/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["provenance"]["properties"]["analysis_performed"]["const"] is False
