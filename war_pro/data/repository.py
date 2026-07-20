from __future__ import annotations

from collections import defaultdict
from hashlib import sha256

from war_pro.platform import NotFoundError, ValidationError

from .integrity import IntegrityReport, IntegrityStatus
from .models import DataRecord, SourceDefinition, SourceSnapshot


class InMemoryDataCatalog:
    """A controlled in-memory catalog used by ET-006 and its tests."""

    def __init__(self) -> None:
        self._sources: dict[str, SourceDefinition] = {}
        self._snapshots: dict[str, SourceSnapshot] = {}
        self._records: dict[str, list[DataRecord]] = defaultdict(list)

    def add_source(self, source: SourceDefinition) -> None:
        if source.source_id in self._sources:
            raise ValidationError(f"source already exists: {source.source_id}")
        self._sources[source.source_id] = source

    def add_snapshot(self, snapshot: SourceSnapshot) -> None:
        if snapshot.snapshot_id in self._snapshots:
            raise ValidationError(f"snapshot already exists: {snapshot.snapshot_id}")
        if snapshot.source_id not in self._sources:
            raise NotFoundError(f"source unavailable: {snapshot.source_id}")
        self._snapshots[snapshot.snapshot_id] = snapshot

    def add_record(self, record: DataRecord) -> None:
        snapshot = self.get_snapshot(record.snapshot_id)
        if snapshot.source_id != record.source_id:
            raise ValidationError("record source_id must match its snapshot source_id")
        if any(item.record_id == record.record_id for item in self._records[record.snapshot_id]):
            raise ValidationError(f"record already exists: {record.record_id}")
        self._records[record.snapshot_id].append(record)

    def list_sources(self) -> tuple[SourceDefinition, ...]:
        return tuple(sorted(self._sources.values(), key=lambda source: source.source_id))

    def list_snapshots(self, source_id: str) -> tuple[SourceSnapshot, ...]:
        self.get_source(source_id)
        return tuple(
            sorted(
                (snapshot for snapshot in self._snapshots.values() if snapshot.source_id == source_id),
                key=lambda snapshot: snapshot.snapshot_id,
            )
        )

    def verify_snapshot_integrity(self, snapshot_id: str, payload: bytes) -> IntegrityReport:
        try:
            snapshot = self.get_snapshot(snapshot_id)
            self.get_source(snapshot.source_id)
        except NotFoundError as exc:
            return IntegrityReport(snapshot_id, IntegrityStatus.MISSING_REFERENCE, (str(exc),))

        duplicate_snapshots = sum(
            item.snapshot_id == snapshot.snapshot_id for item in self._snapshots.values()
        )
        if duplicate_snapshots != 1:
            return IntegrityReport(
                snapshot_id,
                IntegrityStatus.DUPLICATE_IDENTIFIER,
                (f"duplicate snapshot identifier: {snapshot.snapshot_id}",),
            )
        if snapshot.status != "validated":
            return IntegrityReport(
                snapshot_id,
                IntegrityStatus.INVALID_SNAPSHOT,
                (f"snapshot status is not validated: {snapshot.status}",),
            )
        if not isinstance(payload, bytes):
            return IntegrityReport(
                snapshot_id,
                IntegrityStatus.CONTRACT_VIOLATION,
                ("snapshot payload must be bytes",),
            )
        if sha256(payload).hexdigest() != snapshot.content_hash:
            return IntegrityReport(
                snapshot_id,
                IntegrityStatus.INVALID_SNAPSHOT,
                ("snapshot content hash does not match payload",),
            )
        for record in self._records[snapshot_id]:
            if record.snapshot_id != snapshot.snapshot_id or record.source_id != snapshot.source_id:
                return IntegrityReport(
                    snapshot_id,
                    IntegrityStatus.CONTRACT_VIOLATION,
                    (f"record violates snapshot provenance: {record.record_id}",),
                )
        return IntegrityReport(snapshot_id, IntegrityStatus.PASSED)

    def get_source(self, source_id: str) -> SourceDefinition:
        try:
            return self._sources[source_id]
        except KeyError as exc:
            raise NotFoundError(f"source unavailable: {source_id}") from exc

    def get_snapshot(self, snapshot_id: str) -> SourceSnapshot:
        try:
            return self._snapshots[snapshot_id]
        except KeyError as exc:
            raise NotFoundError(f"snapshot unavailable: {snapshot_id}") from exc

    def list_records(self, snapshot_id: str) -> tuple[DataRecord, ...]:
        self.get_snapshot(snapshot_id)
        return tuple(sorted(self._records[snapshot_id], key=lambda record: record.record_id))
