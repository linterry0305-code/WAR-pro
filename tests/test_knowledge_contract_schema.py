from __future__ import annotations

import json
from pathlib import Path


SCHEMA_PATH = Path("schemas/knowledge/knowledge_record.schema.json")


def test_knowledge_contract_schema_is_versioned_and_parseable() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["$id"] == "war-pro/knowledge/knowledge-record/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["contract_version"]["const"] == "war-pro/knowledge/knowledge-record/1.0"
    assert schema["compatibility"] == "new-contract"
    assert schema["introduced_in"] == "ET-018"


def test_knowledge_contract_schema_requires_identity_citations_and_integrity() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    required = set(schema["required"])
    assert {"knowledge_id", "version", "status", "references", "content_hash", "coverage", "gaps"} <= required
    reference = schema["$defs"]["reference"]
    assert {"reference_id", "source_type", "locator", "verification_status", "terms_reference"} <= set(reference["required"])
    assert schema["additionalProperties"] is False


def test_knowledge_contract_schema_declares_published_and_deprecated_lifecycle_rules() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    lifecycle_rules = schema["allOf"]
    assert any(rule["if"]["properties"]["status"].get("const") == "published" for rule in lifecycle_rules)
    assert any("deprecated" in rule["if"]["properties"]["status"].get("enum", []) for rule in lifecycle_rules)
    assert "published_at" in lifecycle_rules[0]["then"]["required"]
    assert {"deprecated_at", "deprecation_reason"} <= set(lifecycle_rules[1]["then"]["required"])
