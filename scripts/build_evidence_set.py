from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an offline Evidence Set JSON from V1 input records.")
    parser.add_argument("input", type=Path, help="Input JSON file")
    parser.add_argument("--output", type=Path, required=True, help="Output JSON file")
    parser.add_argument("--as-of", required=True, help="ISO-8601 analysis timestamp")
    args = parser.parse_args()
    try:
        records = JsonFileAdapter().load(args.input)
        result = EvidencePipeline(ROOT / "config").run(records, datetime.fromisoformat(args.as_of))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
