from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from decision import DecisionEngine


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an offline Decision Brief from an Evidence Set JSON.")
    parser.add_argument("input", type=Path, help="Evidence Set JSON")
    parser.add_argument("--output", type=Path, required=True, help="Decision Brief JSON")
    args = parser.parse_args()
    try:
        evidence_set = json.loads(args.input.read_text(encoding="utf-8"))
        brief = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(brief.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
