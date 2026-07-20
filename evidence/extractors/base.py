from __future__ import annotations

from hashlib import sha1

from evidence.models import Evidence, RawRecord


def make_evidence(record: RawRecord, domain: str, fact: str, direction: str, strength: float, confidence: float, *, value: dict | None = None, tags: list[str] | None = None, conflict_group: str | None = None) -> Evidence:
    fingerprint = f"{record.source}|{record.record_id}|{domain}|{fact}".encode()
    return Evidence(
        evidence_id=f"ev_{sha1(fingerprint).hexdigest()[:16]}", asset=record.asset, domain=domain,
        fact=fact, direction=direction, strength=max(0, min(100, strength)), confidence=max(0, min(100, confidence)),
        source={"name": record.source, "source_type": "official" if record.source in {"TWSE", "MOPS"} else "provided", "published_at": record.observed_at.isoformat()},
        observed_at=record.observed_at, value=value or {}, tags=tags or [],
        raw_reference={"record_id": record.record_id, "record_type": record.record_type}, conflict_group=conflict_group,
    )
