from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from war_pro.knowledge.aggregation import AggregationInput, KnowledgeAggregationEngine
from war_pro.knowledge.historical import HistoricalDataAdapter, HistoricalMarketDataInput
from war_pro.knowledge.macro import MacroDataAdapter, MacroEconomicDataInput
from war_pro.research import ResearchBuilder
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


def test_research_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/research/research_record.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/research/research-record/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["provenance"]["properties"]["analysis_performed"]["const"] is False
