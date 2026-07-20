"""Contract-only historical market-data transformation for WAR Pro v1.1."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from hashlib import sha256
import json
import re
from typing import Any, Mapping, Sequence

from war_pro.platform import ContractError, ValidationError

from .validation import KnowledgeValidationPipeline, KnowledgeValidationReport, KnowledgeValidationStatus


HISTORICAL_ADAPTER_VERSION = "war-pro/knowledge/historical-adapter/1.0"
KNOWLEDGE_CONTRACT_VERSION = "war-pro/knowledge/knowledge-record/1.0"
SOURCE_REGISTRY_CONTRACT_VERSION = "war-pro/knowledge/source-registry-entry/1.0"
TWSE_HISTORICAL_SOURCE_ID = "ksrc-twse-historical-market-data"
TWSE_HISTORICAL_LOCATOR = "https://www.twse.com.tw/"
TWSE_TERMS_REFERENCE = "https://www.twse.com.tw/en/terms/use.html"
_IDENTIFIER = re.compile(r"^[a-z0-9][a-z0-9-]{2,127}$")
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")


@dataclass(frozen=True, slots=True)
class HistoricalMarketDataInput:
    """Caller-provided historical observations; this object never fetches a source."""

    symbol: str
    market: str
    observations: Sequence[Mapping[str, Any]]
    knowledge_version: str
    generated_at: datetime
    source_version: str = "1.0.0"
    source_name: str = "Taiwan Stock Exchange"
    source_provider: str = "Taiwan Stock Exchange"
    source_locator: str = TWSE_HISTORICAL_LOCATOR
    terms_reference: str = TWSE_TERMS_REFERENCE


@dataclass(frozen=True, slots=True)
class HistoricalMetadata:
    source_id: str
    source_version: str
    symbol: str
    market: str
    observation_count: int
    observed_from: str
    observed_to: str
    content_hash: str
    adapter_version: str


@dataclass(frozen=True, slots=True)
class HistoricalKnowledgeArtifact:
    """A transformed Knowledge Record and its in-memory Registry registration."""

    knowledge_record: dict[str, Any]
    source_registry_entry: dict[str, Any]
    metadata: HistoricalMetadata
    validation: KnowledgeValidationReport


class HistoricalDataAdapter:
    """Transform supplied official historical facts into a cited Knowledge Record only."""

    def __init__(self, validator: KnowledgeValidationPipeline | None = None) -> None:
        self._validator = validator or KnowledgeValidationPipeline()

    def transform(self, historical: HistoricalMarketDataInput) -> HistoricalKnowledgeArtifact:
        self._validate_input(historical)
        canonical_observations = _canonical_observations(historical.observations)
        observed_dates = tuple(item["observed_at"] for item in canonical_observations)
        content_hash = _hash({
            "source_id": TWSE_HISTORICAL_SOURCE_ID,
            "source_version": historical.source_version,
            "symbol": historical.symbol,
            "market": historical.market,
            "observations": canonical_observations,
        })
        metadata = HistoricalMetadata(
            source_id=TWSE_HISTORICAL_SOURCE_ID,
            source_version=historical.source_version,
            symbol=historical.symbol,
            market=historical.market,
            observation_count=len(canonical_observations),
            observed_from=min(observed_dates),
            observed_to=max(observed_dates),
            content_hash=content_hash,
            adapter_version=HISTORICAL_ADAPTER_VERSION,
        )
        source = self._source_registration(historical)
        knowledge = self._knowledge_record(historical, metadata)
        validation = self._validator.validate(knowledge, source, historical.generated_at)
        if validation.overall_status is not KnowledgeValidationStatus.VALID:
            raise ContractError("historical data transformation failed Knowledge validation")
        return HistoricalKnowledgeArtifact(knowledge, source, metadata, validation)

    @staticmethod
    def _source_registration(historical: HistoricalMarketDataInput) -> dict[str, Any]:
        metadata_hash = _hash({
            "source_id": TWSE_HISTORICAL_SOURCE_ID,
            "name": historical.source_name,
            "provider": historical.source_provider,
            "canonical_locator": historical.source_locator,
            "terms_reference": historical.terms_reference,
            "source_version": historical.source_version,
        })
        return {
            "source_id": TWSE_HISTORICAL_SOURCE_ID,
            "version": historical.source_version,
            "status": "approved",
            "name": historical.source_name,
            "provider": historical.source_provider,
            "category": "official_publication",
            "trust_level": "authoritative",
            "verification_status": "verified",
            "canonical_locator": historical.source_locator,
            "terms_reference": historical.terms_reference,
            "source_metadata_hash": metadata_hash,
            "approved_at": historical.generated_at.isoformat(),
            "contract_version": SOURCE_REGISTRY_CONTRACT_VERSION,
        }

    @staticmethod
    def _knowledge_record(historical: HistoricalMarketDataInput, metadata: HistoricalMetadata) -> dict[str, Any]:
        source_label = _slug(historical.symbol)
        period = f"{metadata.observed_from}/{metadata.observed_to}"
        return {
            "knowledge_id": f"knw-historical-{source_label}-{metadata.content_hash[:16]}",
            "version": historical.knowledge_version,
            "status": "published",
            "title": f"Historical market-data coverage: {historical.symbol} ({historical.market})",
            "topic": "historical-market-data",
            "principle": "This record declares attributable historical market-data coverage and does not compute analysis, rankings, scores, recommendations, or decisions.",
            "explanation": f"The supplied official historical dataset covers {historical.symbol} on {historical.market} from {metadata.observed_from} through {metadata.observed_to}, with {metadata.observation_count} observations. The dataset identity is preserved by its content hash; individual observations are not interpreted by this adapter.",
            "references": [{
                "reference_id": f"ref-{source_label}-historical-data",
                "source_type": "official_publication",
                "title": historical.source_name,
                "locator": historical.source_locator,
                "verification_status": "verified",
                "terms_reference": historical.terms_reference,
                "attribution_notes": "Historical Data Adapter uses caller-provided observations and does not retrieve, alter, or analyze source content.",
            }],
            "content_hash": metadata.content_hash,
            "coverage": [
                "historical_market_data",
                f"symbol:{historical.symbol}",
                f"market:{historical.market}",
                f"period:{period}",
                f"observation_count:{metadata.observation_count}",
            ],
            "gaps": [
                {"code": "raw_observations_not_embedded", "description": "The Knowledge Record contract declares historical coverage and hash but does not embed raw observations."},
                {"code": "no_analysis", "description": "No return, trend, valuation, prediction, score, recommendation, or decision is produced."},
                {"code": "no_macro_data", "description": "Macro context is not included."},
                {"code": "no_news_data", "description": "News context is not included."},
                {"code": "no_multi_source_reconciliation", "description": "No secondary source comparison is included."},
            ],
            "effective_from": metadata.observed_from,
            "effective_to": metadata.observed_to,
            "published_at": historical.generated_at.isoformat(),
            "contract_version": KNOWLEDGE_CONTRACT_VERSION,
        }

    @staticmethod
    def _validate_input(historical: HistoricalMarketDataInput) -> None:
        if not isinstance(historical, HistoricalMarketDataInput):
            raise ValidationError("historical input must be HistoricalMarketDataInput")
        if not _IDENTIFIER.fullmatch(_slug(historical.symbol)):
            raise ValidationError("symbol must provide a stable identifier")
        if not isinstance(historical.market, str) or not historical.market.strip():
            raise ValidationError("market is required")
        if not _SEMVER.fullmatch(historical.knowledge_version) or not _SEMVER.fullmatch(historical.source_version):
            raise ValidationError("knowledge_version and source_version must be semantic versions")
        if not isinstance(historical.generated_at, datetime) or historical.generated_at.tzinfo is None:
            raise ValidationError("generated_at must be a timezone-aware datetime")
        if not isinstance(historical.observations, Sequence) or isinstance(historical.observations, (str, bytes)) or not historical.observations:
            raise ValidationError("observations must contain one or more caller-provided records")
        for value in (historical.source_name, historical.source_provider, historical.source_locator, historical.terms_reference):
            if not isinstance(value, str) or not value.strip():
                raise ValidationError("source metadata values must be non-empty strings")


def _canonical_observations(observations: Sequence[Mapping[str, Any]]) -> tuple[dict[str, Any], ...]:
    canonical: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, observation in enumerate(observations):
        if not isinstance(observation, Mapping):
            raise ValidationError(f"observations[{index}] must be an object")
        observed_at = observation.get("observed_at")
        if not isinstance(observed_at, str):
            raise ValidationError(f"observations[{index}].observed_at must be an ISO date")
        try:
            date.fromisoformat(observed_at)
        except ValueError as exc:
            raise ValidationError(f"observations[{index}].observed_at must be an ISO date") from exc
        normalized = _canonical_value(dict(observation))
        identity = json.dumps(normalized, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if identity in seen:
            raise ValidationError(f"observations[{index}] duplicates a prior observation")
        seen.add(identity)
        canonical.append(normalized)
    return tuple(sorted(canonical, key=lambda item: (item["observed_at"], json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":")))))


def _canonical_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical_value(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        return [_canonical_value(item) for item in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise ValidationError("historical observation values must be JSON-compatible")


def _hash(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(encoded).hexdigest()


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
