from __future__ import annotations

from typing import Protocol

from .models import DataRecord, SourceDefinition, SourceSnapshot


class DataReadContract(Protocol):
    """Concrete internal realization of IF-DAT-001, version 0.1."""

    def get_source(self, source_id: str) -> SourceDefinition: ...

    def get_snapshot(self, snapshot_id: str) -> SourceSnapshot: ...

    def list_records(self, snapshot_id: str) -> tuple[DataRecord, ...]: ...
