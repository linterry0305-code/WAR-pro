from __future__ import annotations

from datetime import datetime, timezone

from war_pro.knowledge import KnowledgeValidationPipeline, KnowledgeValidationStatus


TIME = datetime(2026, 7, 19, 0, 0, tzinfo=timezone.utc)
HASH = "a" * 64


def _source() -> dict[str, object]:
    return {
        "source_id": "ksrc-primary-writing", "version": "1.0.0", "status": "approved",
        "name": "Example Primary Writing", "provider": "Example Provider",
        "category": "primary_writing", "trust_level": "authoritative",
        "verification_status": "verified", "canonical_locator": "https://example.test/source",
        "terms_reference": "https://example.test/terms", "source_metadata_hash": HASH,
        "approved_at": TIME.isoformat(), "contract_version": "war-pro/knowledge/source-registry-entry/1.0",
    }


def _knowledge() -> dict[str, object]:
    return {
        "knowledge_id": "knw-source-methodology", "version": "1.0.0", "status": "published",
        "title": "Example methodology", "topic": "source-methodology",
        "principle": "Use attributable primary material.",
        "explanation": "A cited source establishes only the scope it declares.",
        "references": [{"reference_id": "ref-primary-writing", "source_type": "primary_writing", "title": "Example Primary Writing", "locator": "https://example.test/source", "verification_status": "verified", "terms_reference": "https://example.test/terms"}],
        "content_hash": HASH, "coverage": ["source methodology"],
        "gaps": [{"code": "market_facts_not_included", "description": "This record does not establish market facts."}],
        "published_at": TIME.isoformat(), "contract_version": "war-pro/knowledge/knowledge-record/1.0",
    }


def test_pipeline_validates_a_published_record_against_an_approved_source() -> None:
    report = KnowledgeValidationPipeline().validate(_knowledge(), _source(), TIME)
    assert report.overall_status is KnowledgeValidationStatus.VALID
    assert not report.findings
    assert report.to_dict()["overall_status"] == "valid"


def test_pipeline_is_deterministic_for_equal_inputs_and_timestamp() -> None:
    pipeline = KnowledgeValidationPipeline()
    assert pipeline.validate(_knowledge(), _source(), TIME) == pipeline.validate(_knowledge(), _source(), TIME)


def test_pipeline_rejects_unverified_published_citation() -> None:
    knowledge = _knowledge()
    knowledge["references"] = [{**knowledge["references"][0], "verification_status": "unverified"}]
    report = KnowledgeValidationPipeline().validate(knowledge, _source(), TIME)
    assert report.overall_status is KnowledgeValidationStatus.CITATION_VIOLATION
    assert any(item.path.endswith("verification_status") for item in report.findings)


def test_pipeline_rejects_unregistered_reference_locator() -> None:
    knowledge = _knowledge()
    knowledge["references"] = [{**knowledge["references"][0], "locator": "https://example.test/other"}]
    report = KnowledgeValidationPipeline().validate(knowledge, _source(), TIME)
    assert report.overall_status is KnowledgeValidationStatus.REFERENCE_VIOLATION
    assert any(item.path == "source.canonical_locator" for item in report.findings)


def test_pipeline_rejects_published_record_without_coverage() -> None:
    knowledge = _knowledge()
    knowledge["coverage"] = []
    assert KnowledgeValidationPipeline().validate(knowledge, _source(), TIME).overall_status is KnowledgeValidationStatus.COVERAGE_VIOLATION


def test_pipeline_rejects_contract_version_mismatch() -> None:
    knowledge = _knowledge()
    knowledge["contract_version"] = "war-pro/knowledge/knowledge-record/2.0"
    assert KnowledgeValidationPipeline().validate(knowledge, _source(), TIME).overall_status is KnowledgeValidationStatus.VERSION_INCOMPATIBLE
