from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

from jsonschema import FormatChecker, RefResolver
from jsonschema.validators import validator_for

from war_pro.knowledge import KnowledgeRepository
from war_pro.knowledge import repository


TIME = "2026-07-24T00:00:00+00:00"
HASH = "a" * 64
SCHEMA_DIR = Path(__file__).resolve().parents[1] / "schemas" / "knowledge"
SCHEMAS = {
    name: json.loads((SCHEMA_DIR / filename).read_text(encoding="utf-8-sig"))
    for name, filename in {
        "receipt": "knowledge_repository_receipt.schema.json",
        "invalid_receipt": "knowledge_repository_invalid_request_receipt.schema.json",
        "response": "knowledge_repository_response.schema.json",
    }.items()
}
SCHEMA_STORE = {schema["$id"]: schema for schema in SCHEMAS.values()}


def _assert_schema_valid(name: str, payload: object) -> None:
    schema = SCHEMAS[name]
    validator = validator_for(schema)(
        schema,
        resolver=RefResolver(schema["$id"], schema, store=SCHEMA_STORE),
        format_checker=FormatChecker(),
    )
    errors = sorted(validator.iter_errors(payload), key=lambda error: list(error.path))
    assert not errors, "\n".join(error.message for error in errors)


def _assert_terminal_response(result: dict[str, object]) -> None:
    _assert_schema_valid("response", result)
    receipt_name = "invalid_receipt" if result["result_code"] == "KREP_INVALID_REQUEST" else "receipt"
    _assert_schema_valid(receipt_name, result["receipt"])


def _write_fixture(root: Path, *, effective: bool = True) -> None:
    knowledge = {
        "knowledge_id": "knw-source-methodology", "version": "1.0.0", "status": "published",
        "title": "Example methodology", "topic": "source-methodology", "principle": "Use attributable primary material.",
        "explanation": "A cited source establishes only the scope it declares.",
        "references": [{"reference_id": "ref-primary-writing", "source_type": "primary_writing", "title": "Example", "locator": "https://example.test/source", "verification_status": "verified", "terms_reference": "https://example.test/terms"}],
        "content_hash": HASH, "coverage": ["source methodology"], "gaps": [], "published_at": TIME,
        "contract_version": "war-pro/knowledge/knowledge-record/1.0",
    }
    if effective:
        knowledge.update({"effective_from": "2026-01-01", "effective_to": "2026-12-31"})
    source = {
        "source_id": "ksrc-primary-writing", "version": "1.0.0", "status": "approved", "name": "Example", "provider": "Example",
        "category": "primary_writing", "trust_level": "authoritative", "verification_status": "verified", "canonical_locator": "https://example.test/source",
        "terms_reference": "https://example.test/terms", "source_metadata_hash": HASH, "approved_at": TIME,
        "contract_version": "war-pro/knowledge/source-registry-entry/1.0",
    }
    entry = {"entry_id": "krep-entry-source-methodology", "knowledge_id": knowledge["knowledge_id"], "knowledge_version": "1.0.0", "knowledge_content_hash": HASH,
        "knowledge_artifact": "artifacts/knowledge/knw-source-methodology.json", "source_id": source["source_id"], "source_version": "1.0.0", "source_metadata_hash": HASH,
        "source_artifact": "artifacts/source/ksrc-primary-writing.json"}
    manifest = {"manifest_id": "krep-manifest-runtime-test", "version": "1.0.0", "entries": [entry], "contract_version": "war-pro/knowledge/repository-manifest/1.1"}
    manifest["manifest_digest"] = sha256(repository._jcs(manifest)).hexdigest()
    for relative, payload in ((entry["knowledge_artifact"], knowledge), (entry["source_artifact"], source), ("manifest.json", manifest)):
        path = root.joinpath(*relative.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload), encoding="utf-8")


def _request(**selector: str) -> dict[str, object]:
    return {"selector": {"knowledge_id": "knw-source-methodology", **selector}, "validation_timestamp": TIME,
            "contract_version": "war-pro/knowledge/repository-request/1.0"}


def _set_manifest(root: Path, manifest: dict[str, object]) -> None:
    material = dict(manifest)
    material.pop("manifest_digest", None)
    manifest["manifest_digest"] = sha256(repository._jcs(material)).hexdigest()
    (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


def test_runtime_resolves_exact_manifest_bound_pair(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request(topic="source-methodology", source_id="ksrc-primary-writing", effective_on="2026-07-24"))
    assert result["result_code"] == "KREP_OK"
    assert result["selected_pair"]["knowledge_id"] == "knw-source-methodology"
    assert result["receipt"]["validation_evidence"]["overall_status"] == "valid"
    _assert_terminal_response(result)


def test_runtime_fails_closed_for_missing_effective_period(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path, effective=False)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request(effective_on="2026-07-24"))
    assert result["result_code"] == "KREP_EFFECTIVE_PERIOD_INVALID"
    assert "selected_pair" not in result
    _assert_terminal_response(result)


def test_invalid_request_uses_privacy_safe_failure_receipt(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve({"validation_timestamp": TIME, "secret": "must-not-appear"})
    receipt = result["receipt"]
    assert result["result_code"] == "KREP_INVALID_REQUEST"
    assert "selector" not in receipt and "validation_timestamp" not in receipt
    assert "secret" not in json.dumps(receipt)
    assert receipt["request_fingerprint"] is not None
    _assert_terminal_response(result)


def test_runtime_rejects_manifest_digest_mismatch(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["manifest_digest"] = "0" * 64
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request())
    assert result["result_code"] == "KREP_MANIFEST_INVALID"
    _assert_terminal_response(result)


def test_runtime_returns_schema_valid_no_match(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request(topic="unmatched"))
    assert result["result_code"] == "KREP_NO_MATCH"
    _assert_terminal_response(result)


def test_runtime_returns_schema_valid_ambiguous_match(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    duplicate = dict(manifest["entries"][0])
    duplicate["entry_id"] = "krep-entry-source-methodology-duplicate"
    manifest["entries"].append(duplicate)
    _set_manifest(tmp_path, manifest)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request())
    assert result["result_code"] == "KREP_AMBIGUOUS_MATCH"
    _assert_terminal_response(result)


def test_runtime_returns_schema_valid_ineligible_lifecycle(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    knowledge_path = tmp_path / "artifacts" / "knowledge" / "knw-source-methodology.json"
    knowledge = json.loads(knowledge_path.read_text(encoding="utf-8"))
    knowledge["status"] = "draft"
    knowledge_path.write_text(json.dumps(knowledge), encoding="utf-8")
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request())
    assert result["result_code"] == "KREP_INELIGIBLE_LIFECYCLE"
    _assert_terminal_response(result)


def test_runtime_returns_schema_valid_artifact_binding_failure(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    source_path = tmp_path / "artifacts" / "source" / "ksrc-primary-writing.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    source["source_id"] = "ksrc-mismatched"
    source_path.write_text(json.dumps(source), encoding="utf-8")
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve(_request())
    assert result["result_code"] == "KREP_BINDING_INCONSISTENT"
    _assert_terminal_response(result)


def test_invalid_request_with_invalid_timestamp_is_schema_valid(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve({"selector": {"knowledge_id": "knw-source-methodology"}, "validation_timestamp": "not-a-timestamp"})
    assert result["result_code"] == "KREP_INVALID_REQUEST"
    _assert_terminal_response(result)


def test_invalid_request_with_unavailable_fingerprint_is_schema_valid(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)
    result = KnowledgeRepository().resolve({"selector": {"knowledge_id": "knw-source-methodology"}, "validation_timestamp": TIME, "extra": float("nan")})
    assert result["result_code"] == "KREP_INVALID_REQUEST"
    assert result["receipt"]["request_fingerprint"] is None
    _assert_terminal_response(result)

def test_runtime_rejects_traversal_manifest_reference(monkeypatch, tmp_path: Path) -> None:
    _write_fixture(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["entries"][0]["knowledge_artifact"] = "artifacts/knowledge/../escape.json"
    _set_manifest(tmp_path, manifest)
    monkeypatch.setattr(repository, "_PACKAGE_REPOSITORY_ROOT", tmp_path)

    result = KnowledgeRepository().resolve(_request())

    assert result["result_code"] == "KREP_MANIFEST_INVALID"
    _assert_terminal_response(result)