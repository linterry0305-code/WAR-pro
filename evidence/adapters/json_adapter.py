from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from evidence.models import RawRecord


class JsonFileAdapter:
    """Offline adapter for example files and future API exports."""

    def load(self, path: Path) -> list[RawRecord]:
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Cannot read input JSON: {path}") from exc
        records = payload.get("records") if isinstance(payload, dict) else payload
        if not isinstance(records, list):
            raise ValueError("Input JSON must be a list or contain a 'records' list.")
        result: list[RawRecord] = []
        for index, record in enumerate(records):
            try:
                result.append(RawRecord(
                    source=str(record["source"]), record_type=str(record["record_type"]),
                    asset=dict(record["asset"]), observed_at=datetime.fromisoformat(record["observed_at"]),
                    data=dict(record["data"]), record_id=record.get("record_id"),
                ))
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid record at index {index}: {exc}") from exc
        return result
