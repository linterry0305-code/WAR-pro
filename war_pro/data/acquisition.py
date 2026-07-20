"""Manual acquisition from the v1.0 official TWSE OpenAPI source."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any, Callable
from urllib.request import Request, urlopen

from war_pro.platform import ContractError, ValidationError

from .models import DataRecord, SourceDefinition, SourceSnapshot
from .repository import InMemoryDataCatalog
from .validation import DataValidationPipeline, ValidationReport, ValidationStatus

TWSE_SOURCE_ID = "SRC-TWSE"
TWSE_MI_INDEX_ENDPOINT = "https://openapi.twse.com.tw/v1/exchangeReport/MI_INDEX"
TWSE_TERMS_REFERENCE = "https://www.twse.com.tw/en/terms/use.html"


@dataclass(frozen=True, slots=True)
class GovernedSnapshot:
    """A validated, immutable result of one user-initiated source retrieval."""

    source: SourceDefinition
    snapshot: SourceSnapshot
    record: DataRecord
    payload: bytes
    validation: ValidationReport


class ManualTwseSnapshotAcquirer:
    """Fetch one official TWSE OpenAPI resource and place it in the governed catalog."""

    def __init__(
        self,
        catalog: InMemoryDataCatalog,
        *,
        fetch: Callable[[str], bytes] | None = None,
    ) -> None:
        self._catalog = catalog
        self._fetch = fetch or self._fetch_official_source

    def acquire(self, retrieved_at: datetime | None = None) -> GovernedSnapshot:
        """Run a user-initiated acquisition; source failures fail closed."""
        timestamp = retrieved_at or datetime.now(timezone.utc)
        if not isinstance(timestamp, datetime):
            raise ValidationError("retrieved_at must be a datetime")
        if timestamp.tzinfo is None:
            raise ValidationError("retrieved_at must be timezone-aware")

        try:
            raw_payload = self._fetch(TWSE_MI_INDEX_ENDPOINT)
        except Exception as exc:
            raise ContractError("TWSE snapshot acquisition failed") from exc
        if not isinstance(raw_payload, bytes) or not raw_payload:
            raise ContractError("TWSE snapshot acquisition returned no byte payload")

        try:
            decoded: Any = json.loads(raw_payload.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContractError("TWSE snapshot payload is not valid UTF-8 JSON") from exc

        canonical_payload = json.dumps(
            decoded, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        digest = sha256(canonical_payload).hexdigest()
        snapshot_id = f"twse-mi-index-{digest[:24]}"
        source = SourceDefinition(
            source_id=TWSE_SOURCE_ID,
            name="Taiwan Stock Exchange OpenAPI",
            trust_score=100,
            classification="public",
            terms_reference=TWSE_TERMS_REFERENCE,
        )
        snapshot = SourceSnapshot(
            snapshot_id=snapshot_id,
            source_id=source.source_id,
            retrieved_at=timestamp,
            content_hash=digest,
            status="validated",
        )
        record = DataRecord(
            record_id=f"{snapshot_id}-market-index",
            snapshot_id=snapshot_id,
            source_id=source.source_id,
            record_type="twse_market_index_snapshot",
            observed_at=timestamp,
            payload={
                "endpoint": TWSE_MI_INDEX_ENDPOINT,
                "retrieval_time_is_as_of_time": True,
                "data": decoded,
            },
        )

        self._add_if_absent(source, snapshot, record)
        validation = DataValidationPipeline(self._catalog).validate(
            snapshot.snapshot_id, canonical_payload, timestamp
        )
        if validation.overall_status is not ValidationStatus.VALID:
            raise ContractError("TWSE snapshot failed governed validation")
        return GovernedSnapshot(source, snapshot, record, canonical_payload, validation)

    def _add_if_absent(
        self, source: SourceDefinition, snapshot: SourceSnapshot, record: DataRecord
    ) -> None:
        try:
            self._catalog.get_source(source.source_id)
        except Exception:
            self._catalog.add_source(source)
        try:
            self._catalog.get_snapshot(snapshot.snapshot_id)
            return
        except Exception:
            self._catalog.add_snapshot(snapshot)
            self._catalog.add_record(record)

    @staticmethod
    def _fetch_official_source(endpoint: str) -> bytes:
        request = Request(endpoint, headers={"User-Agent": "WAR-Pro/1.0"})
        with urlopen(request, timeout=20) as response:  # noqa: S310
            return response.read()
