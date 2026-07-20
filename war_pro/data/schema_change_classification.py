from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import Any, Mapping

from war_pro.platform import ValidationError

from .compatibility_report import CompatibilitySeverity
from .schema_compatibility import CompatibilityResult


class SchemaChangeType(StrEnum):
    ADDITION = "addition"
    REMOVAL = "removal"
    RENAME = "rename"
    TYPE_CHANGE = "type_change"
    CONSTRAINT_CHANGE = "constraint_change"
    METADATA_CHANGE = "metadata_change"
    DEPRECATION = "deprecation"
    DOCUMENTATION_CHANGE = "documentation_change"
    UNKNOWN = "unknown"


class CompatibilityHint(StrEnum):
    COMPATIBLE = "compatible"
    INCOMPATIBLE = "incompatible"
    NOT_PROVIDED = "not_provided"


@dataclass(frozen=True, slots=True)
class SchemaChange:
    change_type: SchemaChangeType
    target_path: str
    previous_value: object | None
    current_value: object | None
    severity: CompatibilitySeverity
    compatibility_hint: CompatibilityHint

    def to_dict(self) -> dict[str, object]:
        return {
            "change_type": self.change_type.value,
            "target_path": self.target_path,
            "previous_value": self.previous_value,
            "current_value": self.current_value,
            "severity": self.severity.value,
            "compatibility_hint": self.compatibility_hint.value,
        }


@dataclass(frozen=True, slots=True)
class SchemaChangeClassificationReport:
    report_version: str
    generation_timestamp: datetime
    target_schema: str
    compared_schema_version: str | None
    current_schema_version: str
    changes: tuple[SchemaChange, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "report_version": self.report_version,
            "generation_timestamp": self.generation_timestamp.isoformat(),
            "target_schema": self.target_schema,
            "compared_schema_version": self.compared_schema_version,
            "current_schema_version": self.current_schema_version,
            "changes": [change.to_dict() for change in self.changes],
        }


class SchemaChangeClassifier:
    """Classifies atomic Schema differences without deciding compatibility."""

    _METADATA_FIELDS = frozenset({"$id", "$schema", "schema_version", "compatibility", "stability", "introduced_in"})
    _DOCUMENTATION_FIELDS = frozenset({"title", "description"})
    _ROOT_CONSTRAINT_FIELDS = frozenset({"additionalProperties"})

    def __init__(self, report_version: str = "0.1") -> None:
        self._report_version = report_version

    def classify(
        self,
        previous_schema: Mapping[str, Any],
        current_schema: Mapping[str, Any],
        generation_timestamp: datetime,
        compatibility_result: CompatibilityResult | None = None,
    ) -> SchemaChangeClassificationReport:
        target_schema = self._required_metadata(current_schema, "$id")
        current_version = self._required_metadata(current_schema, "schema_version")
        previous_properties = self._properties(previous_schema)
        current_properties = self._properties(current_schema)
        hint = self._hint(compatibility_result)
        changes: list[SchemaChange] = []

        for name in sorted(set(current_properties) - set(previous_properties)):
            changes.append(self._change(SchemaChangeType.ADDITION, f"/properties/{name}", None, current_properties[name], CompatibilitySeverity.INFO, hint))
        for name in sorted(set(previous_properties) - set(current_properties)):
            changes.append(self._change(SchemaChangeType.REMOVAL, f"/properties/{name}", previous_properties[name], None, CompatibilitySeverity.WARNING, hint))
        for name in sorted(set(previous_properties) & set(current_properties)):
            changes.extend(self._classify_property(name, previous_properties[name], current_properties[name], hint))

        changes.extend(self._classify_required(previous_schema, current_schema, hint))
        changes.extend(self._classify_root_fields(previous_schema, current_schema, hint))
        ordered_changes = tuple(sorted(changes, key=lambda change: (change.target_path, change.change_type.value)))
        return SchemaChangeClassificationReport(
            report_version=self._report_version,
            generation_timestamp=generation_timestamp,
            target_schema=target_schema,
            compared_schema_version=self._optional_metadata(previous_schema, "schema_version"),
            current_schema_version=current_version,
            changes=ordered_changes,
        )

    def _classify_property(
        self,
        name: str,
        previous: Mapping[str, Any],
        current: Mapping[str, Any],
        hint: CompatibilityHint,
    ) -> list[SchemaChange]:
        changes: list[SchemaChange] = []
        base_path = f"/properties/{name}"
        if previous.get("type") != current.get("type"):
            changes.append(self._change(SchemaChangeType.TYPE_CHANGE, f"{base_path}/type", previous.get("type"), current.get("type"), CompatibilitySeverity.WARNING, hint))
        for field in sorted((set(previous) | set(current)) - {"type", "description", "title"}):
            if previous.get(field) != current.get(field):
                changes.append(self._change(SchemaChangeType.CONSTRAINT_CHANGE, f"{base_path}/{field}", previous.get(field), current.get(field), CompatibilitySeverity.INFO, hint))
        for field in sorted({"title", "description"}):
            if previous.get(field) != current.get(field):
                changes.append(self._change(SchemaChangeType.DOCUMENTATION_CHANGE, f"{base_path}/{field}", previous.get(field), current.get(field), CompatibilitySeverity.INFO, hint))
        return changes

    def _classify_required(
        self,
        previous_schema: Mapping[str, Any],
        current_schema: Mapping[str, Any],
        hint: CompatibilityHint,
    ) -> list[SchemaChange]:
        previous_required = set(previous_schema.get("required", ()))
        current_required = set(current_schema.get("required", ()))
        changes: list[SchemaChange] = []
        for field in sorted(current_required - previous_required):
            changes.append(self._change(SchemaChangeType.CONSTRAINT_CHANGE, f"/required/{field}", None, field, CompatibilitySeverity.WARNING, hint))
        for field in sorted(previous_required - current_required):
            changes.append(self._change(SchemaChangeType.CONSTRAINT_CHANGE, f"/required/{field}", field, None, CompatibilitySeverity.INFO, hint))
        return changes

    def _classify_root_fields(
        self,
        previous_schema: Mapping[str, Any],
        current_schema: Mapping[str, Any],
        hint: CompatibilityHint,
    ) -> list[SchemaChange]:
        changes: list[SchemaChange] = []
        for field in sorted(self._ROOT_CONSTRAINT_FIELDS):
            if previous_schema.get(field) != current_schema.get(field):
                changes.append(self._change(SchemaChangeType.CONSTRAINT_CHANGE, f"/{field}", previous_schema.get(field), current_schema.get(field), CompatibilitySeverity.INFO, hint))
        for field in sorted(self._METADATA_FIELDS):
            if previous_schema.get(field) != current_schema.get(field):
                changes.append(self._change(SchemaChangeType.METADATA_CHANGE, f"/{field}", previous_schema.get(field), current_schema.get(field), CompatibilitySeverity.INFO, hint))
        if previous_schema.get("deprecated_in") != current_schema.get("deprecated_in"):
            changes.append(self._change(SchemaChangeType.DEPRECATION, "/deprecated_in", previous_schema.get("deprecated_in"), current_schema.get("deprecated_in"), CompatibilitySeverity.WARNING, hint))
        for field in sorted(self._DOCUMENTATION_FIELDS):
            if previous_schema.get(field) != current_schema.get(field):
                changes.append(self._change(SchemaChangeType.DOCUMENTATION_CHANGE, f"/{field}", previous_schema.get(field), current_schema.get(field), CompatibilitySeverity.INFO, hint))
        return changes

    @staticmethod
    def _properties(schema: Mapping[str, Any]) -> Mapping[str, Mapping[str, Any]]:
        properties = schema.get("properties", {})
        if not isinstance(properties, Mapping):
            raise ValidationError("schema properties must be a mapping")
        if not all(isinstance(name, str) and isinstance(value, Mapping) for name, value in properties.items()):
            raise ValidationError("schema properties must map strings to object definitions")
        return properties

    @staticmethod
    def _required_metadata(schema: Mapping[str, Any], field: str) -> str:
        value = schema.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"schema metadata {field} must be a non-empty string")
        return value

    @staticmethod
    def _optional_metadata(schema: Mapping[str, Any], field: str) -> str | None:
        value = schema.get(field)
        return value if isinstance(value, str) and value.strip() else None

    @staticmethod
    def _hint(result: CompatibilityResult | None) -> CompatibilityHint:
        if result is None:
            return CompatibilityHint.NOT_PROVIDED
        return CompatibilityHint.COMPATIBLE if result.is_backward_compatible else CompatibilityHint.INCOMPATIBLE

    @staticmethod
    def _change(
        change_type: SchemaChangeType,
        target_path: str,
        previous_value: object | None,
        current_value: object | None,
        severity: CompatibilitySeverity,
        compatibility_hint: CompatibilityHint,
    ) -> SchemaChange:
        return SchemaChange(
            change_type=change_type,
            target_path=target_path,
            previous_value=SchemaChangeClassifier._canonical_value(previous_value),
            current_value=SchemaChangeClassifier._canonical_value(current_value),
            severity=severity,
            compatibility_hint=compatibility_hint,
        )

    @staticmethod
    def _canonical_value(value: object | None) -> object | None:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        return json.loads(json.dumps(value, sort_keys=True, separators=(",", ":")))
