from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from war_pro.knowledge.historical import HistoricalDataAdapter, HistoricalMarketDataInput, TWSE_HISTORICAL_SOURCE_ID
from war_pro.platform import ValidationError


TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def _input(observations: tuple[dict[str, object], ...] | None = None) -> HistoricalMarketDataInput:
    return HistoricalMarketDataInput(
        symbol="2330",
        market="TWSE",
        observations=observations or (
            {"observed_at": "2026-07-17", "close": 1080.0, "volume": 123456},
            {"observed_at": "2026-07-18", "close": 1090.0, "volume": 234567},
        ),
        knowledge_version="1.0.0",
        generated_at=TIME,
    )


def test_historical_adapter_builds_valid_knowledge_and_source_registration() -> None:
    artifact = HistoricalDataAdapter().transform(_input())

    assert artifact.validation.overall_status.value == "valid"
    assert artifact.source_registry_entry["source_id"] == TWSE_HISTORICAL_SOURCE_ID
    assert artifact.source_registry_entry["status"] == "approved"
    assert artifact.knowledge_record["contract_version"] == "war-pro/knowledge/knowledge-record/1.0"
    assert artifact.knowledge_record["references"][0]["locator"] == artifact.source_registry_entry["canonical_locator"]


def test_historical_adapter_is_deterministic_when_observation_order_changes() -> None:
    first = HistoricalDataAdapter().transform(_input())
    second = HistoricalDataAdapter().transform(_input(tuple(reversed(_input().observations))))

    assert first.metadata.content_hash == second.metadata.content_hash
    assert first.knowledge_record == second.knowledge_record
    assert first.source_registry_entry == second.source_registry_entry


def test_historical_adapter_declares_coverage_and_non_analysis_gaps() -> None:
    artifact = HistoricalDataAdapter().transform(_input())

    assert "historical_market_data" in artifact.knowledge_record["coverage"]
    assert any(gap["code"] == "no_analysis" for gap in artifact.knowledge_record["gaps"])
    assert any(gap["code"] == "raw_observations_not_embedded" for gap in artifact.knowledge_record["gaps"])


def test_historical_adapter_rejects_invalid_observation_dates() -> None:
    with pytest.raises(ValidationError):
        HistoricalDataAdapter().transform(_input(({"observed_at": "invalid-date"},)))


def test_historical_input_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/knowledge/historical_market_data_input.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/knowledge/historical-market-data-input/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["observations"]["items"]["required"] == ["observed_at"]
