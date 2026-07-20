from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from committee import WuzhiReviewCommittee


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an offline WUZHI framework review report.")
    parser.add_argument("evidence_set", type=Path, help="Evidence Set JSON")
    parser.add_argument("decision_brief", type=Path, help="Decision Brief JSON")
    parser.add_argument("--output", type=Path, required=True, help="Committee report JSON")
    args = parser.parse_args()
    try:
        evidence_set = json.loads(args.evidence_set.read_text(encoding="utf-8"))
        decision_brief = json.loads(args.decision_brief.read_text(encoding="utf-8"))
        report = WuzhiReviewCommittee().review(decision_brief, evidence_set)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
