from __future__ import annotations

import json
from pathlib import Path


SCHEMA_PATH = Path("schemas/knowledge/knowledge_source_registry_entry.schema.json")


def test_source_registry_schema_is_versioned_and_parseable() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["$id"] == "war-pro/knowledge/source-registry-entry/1.0"
    assert schema["schema_version"] == "1.0.0"
    assert schema["properties"]["contract_version"]["const"] == "war-pro/knowledge/source-registry-entry/1.0"
    assert schema["introduced_in"] == "ET-019"


def test_source_registry_schema_requires_governance_metadata() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    required = set(schema["required"])
    assert {"source_id", "version", "status", "category", "trust_level", "verification_status", "canonical_locator", "terms_reference", "source_metadata_hash"} <= required
    assert schema["additionalProperties"] is False
    assert set(schema["properties"]["trust_level"]["enum"]) == {"unrated", "provisional", "established", "authoritative"}


def test_source_registry_schema_declares_lifecycle_conditions() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))

    rules = schema["allOf"]
    approved = next(rule for rule in rules if rule["if"]["properties"]["status"].get("const") == "approved")
    suspended = next(rule for rule in rules if rule["if"]["properties"]["status"].get("const") == "suspended")
    deprecated = next(rule for rule in rules if "deprecated" in rule["if"]["properties"]["status"].get("enum", []))
    assert "approved_at" in approved["then"]["required"]
    assert {"suspended_at", "suspension_reason"} <= set(suspended["then"]["required"])
    assert {"deprecated_at", "deprecation_reason"} <= set(deprecated["then"]["required"])
