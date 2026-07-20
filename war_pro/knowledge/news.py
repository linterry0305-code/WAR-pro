"""Pure official-news transformation for WAR Pro v1.1."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json
import re
from typing import Any, Mapping

from war_pro.platform import ContractError, ValidationError

from .validation import KnowledgeValidationPipeline, KnowledgeValidationReport, KnowledgeValidationStatus


NEWS_ADAPTER_VERSION = "war-pro/knowledge/news-adapter/1.0"
KNOWLEDGE_CONTRACT_VERSION = "war-pro/knowledge/knowledge-record/1.0"
SOURCE_REGISTRY_CONTRACT_VERSION = "war-pro/knowledge/source-registry-entry/1.0"
_IDENTIFIER = re.compile(r"^[a-z0-9][a-z0-9-]{2,127}$")
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")


@dataclass(frozen=True, slots=True)
class OfficialNewsInput:
    """One caller-provided official news article; it has no retrieval or analysis behavior."""

    source_id: str
    source_name: str
    publisher: str
    source_locator: str
    terms_reference: str
    source_version: str
    headline: str
    publication_time: datetime
    language: str
    category: str
    original_content: str
    metadata: Mapping[str, Any]
    knowledge_version: str
    generated_at: datetime
    url: str | None = None
    article_identifier: str | None = None


@dataclass(frozen=True, slots=True)
class NewsMetadata:
    source_id: str
    publisher: str
    source_version: str
    headline: str
    publication_time: str
    language: str
    category: str
    article_identifier: str | None
    content_hash: str
    adapter_version: str


@dataclass(frozen=True, slots=True)
class NewsKnowledgeArtifact:
    knowledge_record: dict[str, Any]
    source_registry_entry: dict[str, Any]
    metadata: NewsMetadata
    validation: KnowledgeValidationReport


class NewsDataAdapter:
    """Transform caller-provided official news content without any interpretation."""

    def __init__(self, validator: KnowledgeValidationPipeline | None = None) -> None:
        self._validator = validator or KnowledgeValidationPipeline()

    def transform(self, news: OfficialNewsInput) -> NewsKnowledgeArtifact:
        self._validate_input(news)
        normalized = _normal_form(news)
        content_hash = _hash(normalized)
        metadata = NewsMetadata(
            source_id=news.source_id,
            publisher=news.publisher,
            source_version=news.source_version,
            headline=news.headline,
            publication_time=news.publication_time.isoformat(),
            language=news.language,
            category=news.category,
            article_identifier=news.article_identifier,
            content_hash=content_hash,
            adapter_version=NEWS_ADAPTER_VERSION,
        )
        source = self._source_registration(news)
        knowledge = self._knowledge_record(news, metadata)
        validation = self._validator.validate(knowledge, source, news.generated_at)
        if validation.overall_status is not KnowledgeValidationStatus.VALID:
            raise ContractError("news data transformation failed Knowledge validation")
        return NewsKnowledgeArtifact(knowledge, source, metadata, validation)

    @staticmethod
    def _source_registration(news: OfficialNewsInput) -> dict[str, Any]:
        source_metadata_hash = _hash({
            "source_id": news.source_id,
            "source_name": news.source_name,
            "publisher": news.publisher,
            "source_locator": news.source_locator,
            "terms_reference": news.terms_reference,
            "source_version": news.source_version,
        })
        return {
            "source_id": news.source_id,
            "version": news.source_version,
            "status": "approved",
            "name": news.source_name,
            "provider": news.publisher,
            "category": "official_publication",
            "trust_level": "authoritative",
            "verification_status": "verified",
            "canonical_locator": news.source_locator,
            "terms_reference": news.terms_reference,
            "source_metadata_hash": source_metadata_hash,
            "approved_at": news.generated_at.isoformat(),
            "contract_version": SOURCE_REGISTRY_CONTRACT_VERSION,
        }

    @staticmethod
    def _knowledge_record(news: OfficialNewsInput, metadata: NewsMetadata) -> dict[str, Any]:
        article = _slug(news.article_identifier or news.headline)
        locator = news.url or news.source_locator
        return {
            "knowledge_id": f"knw-news-{article}-{metadata.content_hash[:16]}",
            "version": news.knowledge_version,
            "status": "published",
            "title": news.headline,
            "topic": "official-news",
            "principle": "This record preserves caller-provided official news facts and original content without summary, sentiment, classification, analysis, recommendation, or decision.",
            "explanation": f"Publisher={news.publisher}; publication_time={metadata.publication_time}; language={news.language}; category={news.category}; article_identifier={news.article_identifier or 'unavailable'}. Original content follows exactly as provided:\n{news.original_content}",
            "references": [{
                "reference_id": f"ref-{article}-official-news",
                "source_type": "official_publication",
                "title": news.source_name,
                "locator": news.source_locator,
                "verification_status": "verified",
                "terms_reference": news.terms_reference,
                "attribution_notes": f"Article URL: {locator}. News Data Adapter preserves caller-provided original content and makes no interpretation.",
            }],
            "content_hash": metadata.content_hash,
            "coverage": [
                "official_news",
                f"publisher:{news.publisher}",
                f"language:{news.language}",
                f"category:{news.category}",
                f"article_identifier:{news.article_identifier or 'unavailable'}",
            ],
            "gaps": [
                {"code": "no_summary", "description": "No summary or summarization is generated; the supplied original content is preserved."},
                {"code": "no_sentiment_analysis", "description": "No sentiment, opinion, or opinion-mining result is generated."},
                {"code": "no_topic_classification", "description": "Category is caller-provided; no topic classification is performed."},
                {"code": "no_event_detection", "description": "No event detection or trend detection is performed."},
                {"code": "no_multi_source_reconciliation", "description": "No secondary source comparison or merge is included."},
            ],
            "published_at": news.generated_at.isoformat(),
            "contract_version": KNOWLEDGE_CONTRACT_VERSION,
        }

    @staticmethod
    def _validate_input(news: OfficialNewsInput) -> None:
        if not isinstance(news, OfficialNewsInput):
            raise ValidationError("news input must be OfficialNewsInput")
        if not isinstance(news.source_id, str) or not news.source_id.startswith("ksrc-") or not _IDENTIFIER.fullmatch(news.source_id):
            raise ValidationError("source_id must be a stable ksrc-style identifier")
        if not _SEMVER.fullmatch(news.source_version) or not _SEMVER.fullmatch(news.knowledge_version):
            raise ValidationError("source_version and knowledge_version must be semantic versions")
        for value in (news.source_name, news.publisher, news.source_locator, news.terms_reference, news.headline, news.language, news.category, news.original_content):
            if not isinstance(value, str) or not value.strip():
                raise ValidationError("news source and article fields must be non-empty strings")
        if len(news.headline) > 300:
            raise ValidationError("headline must not exceed 300 characters")
        if len(news.original_content) > 3000:
            raise ValidationError("original_content must not exceed 3000 characters to preserve the Knowledge contract without truncation")
        for value, name in ((news.publication_time, "publication_time"), (news.generated_at, "generated_at")):
            if not isinstance(value, datetime) or value.tzinfo is None:
                raise ValidationError(f"{name} must be a timezone-aware datetime")
        for value, name in ((news.url, "url"), (news.article_identifier, "article_identifier")):
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise ValidationError(f"{name} must be a non-empty string when declared")
        if not isinstance(news.metadata, Mapping):
            raise ValidationError("metadata must be an object")
        _canonical_value(news.metadata)


def _normal_form(news: OfficialNewsInput) -> dict[str, Any]:
    return {
        "source": {
            "source_id": news.source_id,
            "name": news.source_name,
            "publisher": news.publisher,
            "locator": news.source_locator,
            "terms_reference": news.terms_reference,
            "version": news.source_version,
        },
        "headline": news.headline,
        "publication_time": news.publication_time.isoformat(),
        "url": news.url,
        "article_identifier": news.article_identifier,
        "language": news.language,
        "category": news.category,
        "original_content": news.original_content,
        "metadata": _canonical_value(news.metadata),
    }


def _canonical_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical_value(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [_canonical_value(item) for item in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise ValidationError("news metadata values must be JSON-compatible")


def _hash(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(encoded).hexdigest()


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
