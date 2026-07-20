from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from war_pro.knowledge.news import NewsDataAdapter, OfficialNewsInput
from war_pro.platform import ValidationError


TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)


def _input(metadata: dict[str, object] | None = None) -> OfficialNewsInput:
    return OfficialNewsInput(
        source_id="ksrc-official-newsroom", source_name="Example Official Newsroom",
        publisher="Example Public Organization", source_locator="https://example.test/news",
        terms_reference="https://example.test/terms", source_version="1.0.0",
        headline="Official release title", publication_time=TIME, url="https://example.test/news/001",
        article_identifier="news-001", language="en", category="official_release",
        original_content="This is the original official news content.",
        metadata=metadata or {"region": "TW", "release_type": "notice"},
        knowledge_version="1.0.0", generated_at=TIME,
    )


def test_news_adapter_builds_valid_knowledge_and_source_registration() -> None:
    artifact = NewsDataAdapter().transform(_input())

    assert artifact.validation.overall_status.value == "valid"
    assert artifact.source_registry_entry["status"] == "approved"
    assert artifact.knowledge_record["explanation"].endswith("This is the original official news content.")
    assert artifact.knowledge_record["references"][0]["locator"] == artifact.source_registry_entry["canonical_locator"]


def test_news_adapter_is_deterministic_when_metadata_order_changes() -> None:
    first = NewsDataAdapter().transform(_input({"region": "TW", "release_type": "notice"}))
    second = NewsDataAdapter().transform(_input({"release_type": "notice", "region": "TW"}))

    assert first.metadata.content_hash == second.metadata.content_hash
    assert first.knowledge_record == second.knowledge_record
    assert first.source_registry_entry == second.source_registry_entry


def test_news_adapter_declares_non_analysis_gaps() -> None:
    artifact = NewsDataAdapter().transform(_input())

    assert "official_news" in artifact.knowledge_record["coverage"]
    assert any(gap["code"] == "no_summary" for gap in artifact.knowledge_record["gaps"])
    assert any(gap["code"] == "no_sentiment_analysis" for gap in artifact.knowledge_record["gaps"])


def test_news_adapter_rejects_content_that_cannot_fit_without_truncation() -> None:
    with pytest.raises(ValidationError):
        NewsDataAdapter().transform(replace(_input(), original_content="x" * 3001))


def test_news_input_schema_is_versioned() -> None:
    schema = json.loads(Path("schemas/knowledge/official_news_input.schema.json").read_text(encoding="utf-8"))

    assert schema["$id"] == "war-pro/knowledge/official-news-input/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert "summary" not in schema["properties"]
    assert "sentiment" not in schema["properties"]
