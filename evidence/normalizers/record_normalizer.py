from __future__ import annotations

from evidence.models import RawRecord


def normalize_record(record: RawRecord) -> RawRecord:
    """Normalize the asset identity without changing source facts."""
    asset = {key: str(value).strip() for key, value in record.asset.items()}
    asset["market"] = asset.get("market", "TW").upper()
    asset["asset_type"] = asset.get("asset_type", "stock").lower()
    if not asset.get("symbol"):
        raise ValueError("asset.symbol is required")
    return RawRecord(record.source.upper(), record.record_type.lower(), asset, record.observed_at, record.data, record.record_id)
