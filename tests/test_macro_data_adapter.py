from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from war_pro.knowledge.macro import MacroDataAdapter, MacroEconomicDataInput
from war_pro.platform import ValidationError


TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def _input(metadata: dict[str, object] | None = None) -> MacroEconomicDataInput:
    return MacroEconomicDataInput(
        source_id="ksrc-official-macro-cpi", source_name="Example Official Statistics",
        source_provider="Example Statistics Office", source_locator="https://example.test/macro/cpi",
        terms_reference="https://example.test/terms", source_version="1.0.0",
        indicator_name="Consumer Price Index", indicator_code="CPI", release_time=TIME,
        reference_period="2026-06", value={"index": 109.2, "annual_change": 1.4}, unit="index",
        revision_information={"revision": "none"}, metadata=metadata or {"frequency": "monthly", "seasonal_adjustment": False},
        knowledge_version="1.0.0", generated_at=TIME,
    )


def test_macro_adapter_builds_valid_knowledge_and_source_registration() -> None:
    artifact = MacroDataAdapter().transform(_input())

    assert artifact.validation.overall_status.value == "valid"
    assert artifact.source_registry_entry["status"] == "approved"
    assert artifact.knowledge_record["contract_version"] == "war-pro/knowledge/knowledge-record/1.0"
    assert artifact.knowledge_record["references"][0]["locator"] == artifact.source_registry_entry["canonical_locator"]


def test_macro_adapter_is_deterministic_when_metadata_order_changes() -> None:
    first = MacroDataAdapter().transform(_input({"frequency": "monthly", "seasonal_adjustment": False}))
    second = MacroDataAdapter().transform(_input({"seasonal_adjustment": False, "frequency": "monthly"}))

    assert first.metadata.content_hash == second.metadata.content_hash
    assert first.knowledge_record == second.knowledge_record
    assert first.source_registry_entry == second.source_registry_entry


def test_macro_adapter_declares_factual_coverage_and_non_analysis_gaps() -> None:
    artifact = MacroDataAdapter().transform(_input())

    assert "macro_economic_data" in artifact.knowledge_record["coverage"]
    assert any(gap["code"] == "no_macro_analysis" for gap in artifact.knowledge_record["gaps"])
    assert any(gap["code"] == "revision_context_limited" for gap in artifact.knowledge_record["gaps"])


def test_macro_adapter_rejects_invalid_source_identifier() -> None:
    invalid = replace(_input(), source_id="invalid")
    with pytest.raises(ValidationError):
        MacroDataAdapter().transform(invalid)


def test_macro_input_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/knowledge/macro_economic_data_input.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/knowledge/macro-economic-data-input/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert "revision_information" in schema["properties"]
