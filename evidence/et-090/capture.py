from __future__ import annotations

import getpass
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"


def preflight() -> dict[str, object]:
    probe = Path(tempfile.gettempdir()) / f"et090-capture-{os.getpid()}"
    probe.mkdir()
    sample = probe / "probe.txt"
    sample.write_text("ok", encoding="utf-8")
    result = {
        "python": sys.version,
        "executable": sys.executable,
        "platform": platform.platform(),
        "user": getpass.getuser(),
        "temp": os.environ.get("TEMP"),
        "tmp": os.environ.get("TMP"),
        "temp_root": str(probe),
        "create": probe.exists(),
        "read": sample.read_text(encoding="utf-8"),
        "list": len(list(probe.iterdir())),
    }
    shutil.rmtree(probe)
    result["delete"] = not probe.exists()
    return result


def run(label: str, args: list[str]) -> None:
    started = time.time()
    completed = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    elapsed = time.time() - started
    (OUT / f"{label}.stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (OUT / f"{label}.stderr.txt").write_text(completed.stderr, encoding="utf-8")
    metadata = {
        "label": label,
        "command": [str(value) for value in args],
        "cwd": str(ROOT),
        "exit_code": completed.returncode,
        "elapsed_seconds": round(elapsed, 3),
        "environment": {key: os.environ.get(key) for key in ("TEMP", "TMP", "PYTEST_ADDOPTS")},
    }
    (OUT / f"{label}.metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "preflight.json").write_text(json.dumps(preflight(), indent=2), encoding="utf-8")
    run("full-regression", [str(PYTHON), "-m", "pytest", "-q", "-p", "no:cacheprovider"])
