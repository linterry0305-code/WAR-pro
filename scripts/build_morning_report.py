from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from reports import MorningReportBuilder


def _load(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot load JSON: {path}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a deterministic Markdown morning report.")
    parser.add_argument("evidence_set", type=Path)
    parser.add_argument("decision_brief", type=Path)
    parser.add_argument("committee_report", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = MorningReportBuilder().build(_load(args.evidence_set), _load(args.decision_brief), _load(args.committee_report))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
