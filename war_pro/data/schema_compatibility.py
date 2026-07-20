from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True, slots=True)
class CompatibilityResult:
    is_backward_compatible: bool
    reasons: tuple[str, ...]


def assess_backward_compatibility(
    previous: Mapping[str, Any], current: Mapping[str, Any]
) -> CompatibilityResult:
    previous_properties = previous.get("properties", {})
    current_properties = current.get("properties", {})
    previous_required = set(previous.get("required", ()))
    current_required = set(current.get("required", ()))
    reasons: list[str] = []

    removed = previous_required - set(current_properties)
    if removed:
        reasons.append(f"required properties removed: {', '.join(sorted(removed))}")

    new_required = current_required - previous_required
    if new_required:
        reasons.append(f"new required properties added: {', '.join(sorted(new_required))}")

    for name in sorted(previous_required & set(current_properties)):
        old_type = previous_properties.get(name, {}).get("type")
        new_type = current_properties.get(name, {}).get("type")
        if old_type and new_type and old_type != new_type:
            reasons.append(f"property type changed: {name} ({old_type} -> {new_type})")

    return CompatibilityResult(not reasons, tuple(reasons))
