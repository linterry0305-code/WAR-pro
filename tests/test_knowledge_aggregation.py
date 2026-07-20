from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from war_pro.knowledge.aggregation import AggregationInput, KnowledgeAggregationEngine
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


def test_aggregation_contract_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/knowledge/aggregated_knowledge_record.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/knowledge/aggregated-knowledge/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["knowledge_references"]["minItems"] == 2
    assert schema["$defs"]["provenance"]["properties"]["conflicts_resolved"]["const"] is False
