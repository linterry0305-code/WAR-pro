from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from evidence.extractors import (
    extract_fundamental, extract_institutional, extract_macro, extract_risk,
    extract_sentiment, extract_technical, extract_valuation,
)
from evidence.models import Evidence, EvidenceSet, RawRecord
from evidence.normalizers import normalize_record
from evidence.resolvers import resolve_conflicts
from evidence.scorers import apply_quality_and_decay
from evidence.validators import validate_evidence_set


class EvidencePipeline:
    def __init__(self, config_dir: Path):
        self.source_scores = self._load_json_yaml(config_dir / "source_trust.yaml")
        self.lifetimes = self._load_json_yaml(config_dir / "evidence_lifetime.yaml")
        self.extraction_rules = self._load_json_yaml(config_dir / "extraction_rules.yaml")

    @staticmethod
    def _load_json_yaml(path: Path) -> dict:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Config must be JSON-compatible YAML: {path}") from exc

    def run(self, records: list[RawRecord], as_of: datetime) -> EvidenceSet:
        if not records:
            raise ValueError("At least one RawRecord is required.")
        normalized = [normalize_record(record) for record in records]
        first_asset = normalized[0].asset
        if any(record.asset != first_asset for record in normalized):
            raise ValueError("V1 accepts records for one asset only.")
        items: list[Evidence] = []
        for record in normalized:
            for extractor in (extract_technical, extract_institutional, extract_fundamental):
                for item in extractor(record):
                    items.append(apply_quality_and_decay(item, self.source_scores, self.lifetimes, as_of))
            for extractor in (extract_valuation, extract_macro, extract_sentiment, extract_risk):
                for item in extractor(record, self.extraction_rules):
                    items.append(apply_quality_and_decay(item, self.source_scores, self.lifetimes, as_of))
        present = {item.domain for item in items}
        required = ("technical", "institutional_flow", "fundamental")
        gaps = [f"缺少 {domain} 證據" for domain in required if domain not in present]
        result = EvidenceSet(first_asset, as_of, items, resolve_conflicts(items), gaps)
        validate_evidence_set(result.to_dict())
        return result