from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from types import MappingProxyType
from typing import Any, Literal, Mapping

from war_pro.platform import ValidationError

SourceClassification = Literal["public", "internal", "restricted"]
SnapshotStatus = Literal["validated", "partial", "failed"]


def _required_text(value: str, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{field_name} must be a non-empty string")
    return value.strip()


def _freeze(value: Any) -> Any:
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, list):
        return tuple(_freeze(item) for item in value)
    if isinstance(value, tuple):
        return tuple(_freeze(item) for item in value)
    return value


def _immutable_mapping(value: Mapping[str, Any], field_name: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise ValidationError(f"{field_name} must be a mapping")
    return _freeze(value)


@dataclass(frozen=True, slots=True)
class SourceDefinition:
    source_id: str
    name: str
    trust_score: int
    classification: SourceClassification
    terms_reference: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "source_id", _required_text(self.source_id, "source_id"))
        object.__setattr__(self, "name", _required_text(self.name, "name"))
        object.__setattr__(self, "terms_reference", _required_text(self.terms_reference, "terms_reference"))
        if not isinstance(self.trust_score, int) or not 0 <= self.trust_score <= 100:
            raise ValidationError("trust_score must be an integer from 0 to 100")
        if self.classification not in {"public", "internal", "restricted"}:
            raise ValidationError("classification must be public, internal, or restricted")


@dataclass(frozen=True, slots=True)
class SourceSnapshot:
    snapshot_id: str
    source_id: str
    retrieved_at: datetime
    content_hash: str
    status: SnapshotStatus

    def __post_init__(self) -> None:
        object.__setattr__(self, "snapshot_id", _required_text(self.snapshot_id, "snapshot_id"))
        object.__setattr__(self, "source_id", _required_text(self.source_id, "source_id"))
        object.__setattr__(self, "content_hash", _required_text(self.content_hash, "content_hash"))
        if not isinstance(self.retrieved_at, datetime):
            raise ValidationError("retrieved_at must be a datetime")
        if self.status not in {"validated", "partial", "failed"}:
            raise ValidationError("status must be validated, partial, or failed")


@dataclass(frozen=True, slots=True)
class DataRecord:
    record_id: str
    snapshot_id: str
    source_id: str
    record_type: str
    observed_at: datetime
    payload: Mapping[str, Any] = field(repr=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "record_id", _required_text(self.record_id, "record_id"))
        object.__setattr__(self, "snapshot_id", _required_text(self.snapshot_id, "snapshot_id"))
        object.__setattr__(self, "source_id", _required_text(self.source_id, "source_id"))
        object.__setattr__(self, "record_type", _required_text(self.record_type, "record_type"))
        if not isinstance(self.observed_at, datetime):
            raise ValidationError("observed_at must be a datetime")
        object.__setattr__(self, "payload", _immutable_mapping(self.payload, "payload"))

