from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class IntegrityStatus(StrEnum):
    PASSED = "integrity_passed"
    DUPLICATE_IDENTIFIER = "duplicate_identifier"
    MISSING_REFERENCE = "missing_reference"
    INVALID_SNAPSHOT = "invalid_snapshot"
    CONTRACT_VIOLATION = "contract_violation"


@dataclass(frozen=True, slots=True)
class IntegrityReport:
    snapshot_id: str
    status: IntegrityStatus
    messages: tuple[str, ...] = ()

    @property
    def is_valid(self) -> bool:
        return self.status is IntegrityStatus.PASSED
