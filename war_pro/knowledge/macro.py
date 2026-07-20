"""Pure, caller-input macroeconomic data transformation for WAR Pro v1.1."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json
import re
from typing import Any, Mapping

from war_pro.platform import ContractError, ValidationError

from .validation import KnowledgeValidationPipeline, KnowledgeValidationReport, KnowledgeValidationStatus


MACRO_ADAPTER_VERSION = "war-pro/knowledge/macro-adapter/1.0"
KNOWLEDGE_CONTRACT_VERSION = "war-pro/knowledge/knowledge-record/1.0"
SOURCE_REGISTRY_CONTRACT_VERSION = "war-pro/knowledge/source-registry-entry/1.0"
_IDENTIFIER = re.compile(r"^[a-z0-9][a-z0-9-]{2,127}$")
_SEMVER = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")


@dataclass(frozen=True, slots=True)
class MacroEconomicDataInput:
    """One caller-supplied official macro release; it has no retrieval behavior."""

    source_id: str
    source_name: str
    source_provider: str
    source_locator: str
    terms_reference: str
    source_version: str
    indicator_name: str
    indicator_code: str | None
    release_time: datetime
    reference_period: str
    value: Any
    unit: str
    metadata: Mapping[str, Any]
    knowledge_version: str
    generated_at: datetime
    revision_information: Mapping[str, Any] | None = None


@dataclass(frozen=True, slots=True)
class MacroMetadata:
    source_id: str
    source_version: str
    indicator_name: str
    indicator_code: str | None
    release_time: str
    reference_period: str
    unit: str
    content_hash: str
    adapter_version: str


@dataclass(frozen=True, slots=True)
class MacroKnowledgeArtifact:
    """A transformed Knowledge Record plus an in-memory Source Registry entry."""

    knowledge_record: dict[str, Any]
    source_registry_entry: dict[str, Any]
    metadata: MacroMetadata
    validation: KnowledgeValidationReport


class MacroDataAdapter:
    """Transform an official macro release to a Knowledge Record without analysis."""

    def __init__(self, validator: KnowledgeValidationPipeline | None = None) -> None:
        self._validator = validator or KnowledgeValidationPipeline()

    def transform(self, macro: MacroEconomicDataInput) -> MacroKnowledgeArtifact:
        self._validate_input(macro)
        normalized = _normal_form(macro)
        content_hash = _hash(normalized)
        metadata = MacroMetadata(
            source_id=macro.source_id,
            source_version=macro.source_version,
            indicator_name=macro.indicator_name,
            indicator_code=macro.indicator_code,
            release_time=macro.release_time.isoformat(),
            reference_period=macro.reference_period,
            unit=macro.unit,
            content_hash=content_hash,
            adapter_version=MACRO_ADAPTER_VERSION,
        )
        source = self._source_registration(macro)
        knowledge = self._knowledge_record(macro, metadata)
        validation = self._validator.validate(knowledge, source, macro.generated_at)
        if validation.overall_status is not KnowledgeValidationStatus.VALID:
            raise ContractError("macro data transformation failed Knowledge validation")
        return MacroKnowledgeArtifact(knowledge, source, metadata, validation)

    @staticmethod
    def _source_registration(macro: MacroEconomicDataInput) -> dict[str, Any]:
        source_metadata_hash = _hash({
            "source_id": macro.source_id,
            "source_name": macro.source_name,
            "source_provider": macro.source_provider,
            "source_locator": macro.source_locator,
            "terms_reference": macro.terms_reference,
            "source_version": macro.source_version,
        })
        return {
            "source_id": macro.source_id,
            "version": macro.source_version,
            "status": "approved",
            "name": macro.source_name,
            "provider": macro.source_provider,
            "category": "official_publication",
            "trust_level": "authoritative",
            "verification_status": "verified",
            "canonical_locator": macro.source_locator,
            "terms_reference": macro.terms_reference,
            "source_metadata_hash": source_metadata_hash,
            "approved_at": macro.generated_at.isoformat(),
            "contract_version": SOURCE_REGISTRY_CONTRACT_VERSION,
        }

    @staticmethod
    def _knowledge_record(macro: MacroEconomicDataInput, metadata: MacroMetadata) -> dict[str, Any]:
        indicator = _slug(macro.indicator_code or macro.indicator_name)
        value = json.dumps(_canonical_value(macro.value), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        revision = json.dumps(_canonical_value(macro.revision_information), ensure_ascii=False, sort_keys=True, separators=(",", ":")) if macro.revision_information is not None else "not declared"
        return {
            "knowledge_id": f"knw-macro-{indicator}-{metadata.content_hash[:16]}",
            "version": macro.knowledge_version,
            "status": "published",
            "title": f"Macro economic release: {macro.indicator_name}",
            "topic": "macro-economic-data",
            "principle": "This record declares an attributable macroeconomic release and does not calculate trend analysis, forecasts, scores, recommendations, or decisions.",
            "explanation": f"Official release facts: indicator={macro.indicator_name}; code={macro.indicator_code or 'unavailable'}; reference_period={macro.reference_period}; release_time={metadata.release_time}; value={value}; unit={macro.unit}; revision_information={revision}. No interpretation is made.",
            "references": [{
                "reference_id": f"ref-{indicator}-macro-release",
                "source_type": "official_publication",
                "title": macro.source_name,
                "locator": macro.source_locator,
                "verification_status": "verified",
                "terms_reference": macro.terms_reference,
                "attribution_notes": "Macro Data Adapter transforms caller-provided release facts only; it does not retrieve, modify, or analyze source content.",
            }],
            "content_hash": metadata.content_hash,
            "coverage": [
                "macro_economic_data",
                f"indicator:{macro.indicator_name}",
                f"reference_period:{macro.reference_period}",
                f"unit:{macro.unit}",
                f"release_time:{metadata.release_time}",
            ],
            "gaps": [
                {"code": "no_macro_analysis", "description": "No trend, cycle, forecast, interpretation, score, recommendation, or decision is produced."},
                {"code": "no_historical_market_data", "description": "Historical market data is not included."},
                {"code": "no_news_data", "description": "News context is not included."},
                {"code": "no_multi_source_reconciliation", "description": "No secondary source comparison or merge is included."},
                {"code": "revision_context_limited", "description": "Only caller-provided revision information is represented; revision history is not retrieved."},
            ],
            "published_at": macro.generated_at.isoformat(),
            "contract_version": KNOWLEDGE_CONTRACT_VERSION,
        }

    @staticmethod
    def _validate_input(macro: MacroEconomicDataInput) -> None:
        if not isinstance(macro, MacroEconomicDataInput):
            raise ValidationError("macro input must be MacroEconomicDataInput")
        if not isinstance(macro.source_id, str) or not macro.source_id.startswith("ksrc-") or not _IDENTIFIER.fullmatch(macro.source_id):
            raise ValidationError("source_id must be a stable ksrc-style identifier")
        if not _SEMVER.fullmatch(macro.source_version) or not _SEMVER.fullmatch(macro.knowledge_version):
            raise ValidationError("source_version and knowledge_version must be semantic versions")
        for value in (macro.source_name, macro.source_provider, macro.source_locator, macro.terms_reference, macro.indicator_name, macro.reference_period, macro.unit):
            if not isinstance(value, str) or not value.strip():
                raise ValidationError("macro source and indicator metadata must be non-empty strings")
        if macro.indicator_code is not None and (not isinstance(macro.indicator_code, str) or not macro.indicator_code.strip()):
            raise ValidationError("indicator_code must be a non-empty string when declared")
        for value, name in ((macro.release_time, "release_time"), (macro.generated_at, "generated_at")):
            if not isinstance(value, datetime) or value.tzinfo is None:
                raise ValidationError(f"{name} must be a timezone-aware datetime")
        if not isinstance(macro.metadata, Mapping):
            raise ValidationError("metadata must be an object")
        _canonical_value(macro.value)
        _canonical_value(macro.metadata)
        _canonical_value(macro.revision_information)


def _normal_form(macro: MacroEconomicDataInput) -> dict[str, Any]:
    return {
        "source": {
            "source_id": macro.source_id,
            "name": macro.source_name,
            "provider": macro.source_provider,
            "locator": macro.source_locator,
            "terms_reference": macro.terms_reference,
            "version": macro.source_version,
        },
        "indicator": {"name": macro.indicator_name, "code": macro.indicator_code},
        "release_time": macro.release_time.isoformat(),
        "reference_period": macro.reference_period,
        "value": _canonical_value(macro.value),
        "unit": macro.unit,
        "revision_information": _canonical_value(macro.revision_information),
        "metadata": _canonical_value(macro.metadata),
    }


def _canonical_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical_value(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [_canonical_value(item) for item in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise ValidationError("macro data values must be JSON-compatible")


def _hash(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(encoded).hexdigest()


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
