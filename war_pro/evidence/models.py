from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from types import MappingProxyType
from typing import Any, Mapping

from war_pro.platform import ValidationError


def _text(value: str, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{name} must be a non-empty string")
    return value.strip()


def _freeze(value: Any) -> Any:
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, list | tuple):
        return tuple(_freeze(item) for item in value)
    return value


@dataclass(frozen=True, slots=True)
class EvidenceItem:
    item_id: str
    snapshot_id: str
    source_id: str
    source_name: str
    acquisition_time: datetime
    source_contract_version: str
    content_hash: str
    record_id: str
    record_type: str
    observation: Mapping[str, Any] = field(repr=False)

    def __post_init__(self) -> None:
        for name in (
            "item_id", "snapshot_id", "source_id", "source_name", "source_contract_version",
            "content_hash", "record_id", "record_type",
        ):
            object.__setattr__(self, name, _text(getattr(self, name), name))
        if not isinstance(self.acquisition_time, datetime):
            raise ValidationError("acquisition_time must be a datetime")
        if not isinstance(self.observation, Mapping):
            raise ValidationError("observation must be a mapping")
        object.__setattr__(self, "observation", _freeze(self.observation))


@dataclass(frozen=True, slots=True)
class CoverageDeclaration:
    covered: tuple[str, ...]
    not_covered: tuple[str, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "covered", tuple(sorted({_text(item, "covered item") for item in self.covered})))
        object.__setattr__(self, "not_covered", tuple(sorted({_text(item, "not_covered item") for item in self.not_covered})))


@dataclass(frozen=True, slots=True)
class GapDeclaration:
    code: str
    description: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", _text(self.code, "gap code"))
        object.__setattr__(self, "description", _text(self.description, "gap description"))


@dataclass(frozen=True, slots=True)
class EvidencePackage:
    package_id: str
    generated_at: datetime
    contract_version: str
    items: tuple[EvidenceItem, ...]
    coverage: CoverageDeclaration
    gaps: tuple[GapDeclaration, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "package_id", _text(self.package_id, "package_id"))
        object.__setattr__(self, "contract_version", _text(self.contract_version, "contract_version"))
        if not isinstance(self.generated_at, datetime):
            raise ValidationError("generated_at must be a datetime")
        if not self.items:
            raise ValidationError("items must not be empty")
        object.__setattr__(self, "items", tuple(sorted(self.items, key=lambda item: item.item_id)))
        object.__setattr__(self, "gaps", tuple(sorted(self.gaps, key=lambda gap: gap.code)))
