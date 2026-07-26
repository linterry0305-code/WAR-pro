"""Read-only runtime for the fixed Knowledge Repository contract."""
from __future__ import annotations

from datetime import date, datetime
from hashlib import sha256
import json
import math
from pathlib import Path
from typing import Any, Mapping

from jsonschema import FormatChecker
from jsonschema.validators import validator_for

from .validation import KnowledgeValidationPipeline, KnowledgeValidationStatus

_PACKAGE_REPOSITORY_ROOT = Path(__file__).resolve().parents[1] / "knowledge_repository"
_SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schemas" / "knowledge"
_SCHEMAS = {name: json.loads((_SCHEMA_DIR / filename).read_text(encoding="utf-8-sig")) for name, filename in {
    "manifest": "knowledge_repository_manifest.schema.json", "request": "knowledge_repository_request.schema.json"}.items()}
_VALIDATORS = {name: validator_for(schema)(schema, format_checker=FormatChecker()) for name, schema in _SCHEMAS.items()}


class KnowledgeRepository:
    """Resolve only the package-owned manifest; it has no caller path or network input."""

    def __init__(self) -> None:
        self._pipeline = KnowledgeValidationPipeline()

    def resolve(self, request: Any) -> dict[str, Any]:
        invalid = _invalid_findings(request)
        fingerprint = _fingerprint(request)
        if fingerprint is None:
            invalid.append(("KREP_INVALID_REQUEST_FINGERPRINT_UNAVAILABLE", "request_fingerprint"))
        if invalid:
            return _invalid_response(fingerprint, invalid)
        try:
            manifest = self._manifest()
        except _Failure as error:
            return _failure(request, error.code, error.field)
        selector = request["selector"]
        candidates: list[tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]] = []
        invalid_period = False
        ineligible = False
        try:
            for entry in manifest["entries"]:
                if entry["knowledge_id"] != selector["knowledge_id"]:
                    continue
                knowledge, source = self._artifacts(entry)
                if selector.get("topic") is not None and selector["topic"] != knowledge.get("topic"):
                    continue
                if selector.get("source_id") is not None and selector["source_id"] != entry["source_id"]:
                    continue
                if "effective_on" in selector:
                    eligible = _effective(knowledge, selector["effective_on"])
                    if eligible is None:
                        invalid_period = True
                        continue
                    if not eligible:
                        continue
                if knowledge.get("status") != "published" or source.get("status") != "approved":
                    ineligible = True
                    continue
                candidates.append((entry, knowledge, source))
        except _Failure as error:
            return _failure(request, error.code, error.field, manifest)
        if len(candidates) != 1:
            code = "KREP_AMBIGUOUS_MATCH" if len(candidates) > 1 else ("KREP_EFFECTIVE_PERIOD_INVALID" if invalid_period else "KREP_INELIGIBLE_LIFECYCLE" if ineligible else "KREP_NO_MATCH")
            return _failure(request, code, "entry" if code != "KREP_NO_MATCH" else "selector", manifest)
        entry, knowledge, source = candidates[0]
        report = self._pipeline.validate(knowledge, source, _timestamp(request["validation_timestamp"]))
        if report.overall_status is not KnowledgeValidationStatus.VALID:
            return _failure(request, "KREP_VALIDATION_FAILED", "validation", manifest)
        pair = {name: entry[name] for name in ("knowledge_id", "knowledge_version", "knowledge_content_hash", "source_id", "source_version", "source_metadata_hash")}
        digest = sha256(_jcs(report.to_dict())).hexdigest()
        evidence = {"validation_report_id": f"krep-validation-{digest[:32]}", "validation_report_digest": digest, "validation_version": "war-pro/knowledge/validation-report/1.0", "overall_status": "valid"}
        receipt = _hybrid(request, "success", "KREP_OK", (), manifest, pair, evidence)
        return {"outcome": "success", "result_code": "KREP_OK", "receipt": receipt, "selected_pair": pair, "contract_version": "war-pro/knowledge/repository-response/1.1"}

    def _manifest(self) -> Mapping[str, Any]:
        path = _PACKAGE_REPOSITORY_ROOT / "manifest.json"
        if not _safe_file(path, _PACKAGE_REPOSITORY_ROOT):
            raise _Failure("KREP_MANIFEST_UNAVAILABLE", "manifest")
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise _Failure("KREP_MANIFEST_INVALID", "manifest") from exc
        if list(_VALIDATORS["manifest"].iter_errors(manifest)):
            raise _Failure("KREP_MANIFEST_INVALID", "manifest")
        material = dict(manifest)
        digest = material.pop("manifest_digest", None)
        try:
            actual = sha256(_jcs(material)).hexdigest()
        except ValueError as exc:
            raise _Failure("KREP_MANIFEST_INVALID", "manifest") from exc
        if digest != actual:
            raise _Failure("KREP_MANIFEST_INVALID", "manifest")
        return manifest

    def _artifacts(self, entry: Mapping[str, Any]) -> tuple[Mapping[str, Any], Mapping[str, Any]]:
        knowledge_ref = f"artifacts/knowledge/{entry['knowledge_id']}.json"
        source_ref = f"artifacts/source/{entry['source_id']}.json"
        if entry["knowledge_artifact"] != knowledge_ref or entry["source_artifact"] != source_ref:
            raise _Failure("KREP_BINDING_INCONSISTENT", "entry")
        knowledge, source = _load(knowledge_ref), _load(source_ref)
        if not isinstance(knowledge, Mapping) or not isinstance(source, Mapping):
            raise _Failure("KREP_BINDING_INCONSISTENT", "entry")
        expected = ((knowledge, "knowledge_id", entry["knowledge_id"]), (knowledge, "version", entry["knowledge_version"]), (knowledge, "content_hash", entry["knowledge_content_hash"]), (source, "source_id", entry["source_id"]), (source, "version", entry["source_version"]), (source, "source_metadata_hash", entry["source_metadata_hash"]))
        if any(record.get(key) != value for record, key, value in expected):
            raise _Failure("KREP_BINDING_INCONSISTENT", "entry")
        return knowledge, source


class _Failure(Exception):
    def __init__(self, code: str, field: str) -> None:
        self.code, self.field = code, field


def _invalid_findings(request: Any) -> list[tuple[str, str]]:
    if not isinstance(request, Mapping):
        return [("KREP_INVALID_REQUEST_SELECTOR_MISSING", "selector.knowledge_id"), ("KREP_INVALID_REQUEST_TIMESTAMP_MISSING", "validation_timestamp")]
    findings: list[tuple[str, str]] = []
    selector = request.get("selector")
    identifier = selector.get("knowledge_id") if isinstance(selector, Mapping) else None
    if not isinstance(identifier, str) or not identifier.startswith("knw-") or len(identifier) < 7:
        findings.append(("KREP_INVALID_REQUEST_SELECTOR_MISSING" if identifier is None else "KREP_INVALID_REQUEST_SELECTOR_INVALID", "selector.knowledge_id"))
    timestamp = request.get("validation_timestamp")
    if timestamp is None:
        findings.append(("KREP_INVALID_REQUEST_TIMESTAMP_MISSING", "validation_timestamp"))
    elif not isinstance(timestamp, str) or _timestamp_or_none(timestamp) is None:
        findings.append(("KREP_INVALID_REQUEST_TIMESTAMP_INVALID", "validation_timestamp"))
    if not findings and list(_VALIDATORS["request"].iter_errors(request)):
        findings.append(("KREP_INVALID_REQUEST_SELECTOR_INVALID", "selector.knowledge_id"))
    return findings


def _invalid_response(fingerprint: str | None, findings: list[tuple[str, str]]) -> dict[str, Any]:
    ordered = sorted(set(findings))
    receipt = {"receipt_id": _receipt_id("invalid", fingerprint or "unavailable"), "receipt_version": "1.0.0", "outcome": "failure", "result_code": "KREP_INVALID_REQUEST", "request_fingerprint": fingerprint, "findings": [{"code": code, "ordinal": index, "field": field} for index, (code, field) in enumerate(ordered, 1)], "contract_version": "war-pro/knowledge/repository-invalid-request-receipt/1.0"}
    return {"outcome": "failure", "result_code": "KREP_INVALID_REQUEST", "receipt": receipt, "contract_version": "war-pro/knowledge/repository-response/1.1"}


def _failure(request: Mapping[str, Any], code: str, field: str, manifest: Mapping[str, Any] | None = None) -> dict[str, Any]:
    return {"outcome": "failure", "result_code": code, "receipt": _hybrid(request, "failure", code, ((code, field),), manifest), "contract_version": "war-pro/knowledge/repository-response/1.1"}


def _hybrid(request: Mapping[str, Any], outcome: str, code: str, findings: tuple[tuple[str, str], ...], manifest: Mapping[str, Any] | None = None, pair: Mapping[str, Any] | None = None, evidence: Mapping[str, Any] | None = None) -> dict[str, Any]:
    receipt: dict[str, Any] = {"receipt_id": _receipt_id("hybrid", code, _fingerprint(request) or "unavailable"), "receipt_version": "1.0.0", "outcome": outcome, "result_code": code, "selector": dict(request["selector"]), "validation_timestamp": request["validation_timestamp"], "findings": [{"code": item_code, "ordinal": index, "field": item_field} for index, (item_code, item_field) in enumerate(findings, 1)], "contract_version": "war-pro/knowledge/repository-receipt/1.0"}
    if manifest is not None:
        receipt["manifest"] = {"manifest_id": manifest["manifest_id"], "version": manifest["version"], "digest": manifest["manifest_digest"]}
    if pair is not None:
        receipt["selected_pair"] = dict(pair)
    if evidence is not None:
        receipt["validation_evidence"] = dict(evidence)
    return receipt


def _load(reference: str) -> Any:
    path = _PACKAGE_REPOSITORY_ROOT.joinpath(*reference.split("/"))
    if not _safe_file(path, _PACKAGE_REPOSITORY_ROOT):
        raise _Failure("KREP_BINDING_INCONSISTENT", "entry")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise _Failure("KREP_BINDING_INCONSISTENT", "entry") from exc


def _safe_file(path: Path, root: Path) -> bool:
    try:
        original_root = root
        root = root.resolve(strict=True)
        path.relative_to(root)
        current = root
        if original_root.is_symlink() or current.is_symlink():
            return False
        for part in path.relative_to(root).parts:
            current /= part
            if current.is_symlink():
                return False
        return path.is_file() and not path.is_symlink()
    except (OSError, ValueError):
        return False


def _effective(knowledge: Mapping[str, Any], value: str) -> bool | None:
    try:
        return date.fromisoformat(knowledge["effective_from"]) <= date.fromisoformat(value) <= date.fromisoformat(knowledge["effective_to"])
    except (KeyError, TypeError, ValueError):
        return None


def _timestamp(value: str) -> datetime:
    parsed = _timestamp_or_none(value)
    if parsed is None:
        raise ValueError("validated timestamp")
    return parsed


def _timestamp_or_none(value: str) -> datetime | None:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else None
    except ValueError:
        return None


def _fingerprint(value: Any) -> str | None:
    try:
        if not isinstance(value, (Mapping, list, tuple)):
            raise ValueError("top-level JSON must be object or array")
        return sha256(_jcs(value)).hexdigest()
    except ValueError:
        return None


def _jcs(value: Any) -> bytes:
    return _canonical(value).encode("utf-8")


def _canonical(value: Any) -> str:
    if value is None: return "null"
    if value is True: return "true"
    if value is False: return "false"
    if isinstance(value, str): return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    if isinstance(value, int) and not isinstance(value, bool): return str(value)
    if isinstance(value, float):
        if not math.isfinite(value): raise ValueError("non-finite JSON number")
        if value == 0: return "0"
        text = repr(value).lower()
        if "e" in text:
            mantissa, exponent = text.split("e")
            exponent = int(exponent)
            if 1e-6 <= abs(value) < 1e21: return format(value, ".15f").rstrip("0").rstrip(".")
            return mantissa.removesuffix(".0") + "e" + ("+" if exponent >= 0 else "") + str(exponent)
        return text.removesuffix(".0")
    if isinstance(value, Mapping):
        if not all(isinstance(key, str) for key in value): raise ValueError("non-string object key")
        return "{" + ",".join(f"{_canonical(key)}:{_canonical(value[key])}" for key in sorted(value, key=lambda key: key.encode("utf-16-be"))) + "}"
    if isinstance(value, (list, tuple)): return "[" + ",".join(_canonical(item) for item in value) + "]"
    raise ValueError("non-JSON value")


def _receipt_id(kind: str, *parts: str) -> str:
    digest = sha256('|'.join(parts).encode()).hexdigest()[:32]
    if kind == "hybrid":
        return f"krep-receipt-{digest}"
    if kind == "invalid":
        return f"krep-invalid-request-receipt-{digest}"
    return f"krep-{kind}-receipt-{digest}"
