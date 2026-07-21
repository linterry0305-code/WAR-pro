from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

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
