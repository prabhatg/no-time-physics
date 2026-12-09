#!/usr/bin/env python3
"""Verify the prospective packet without creating held observations."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    root = Path(__file__).resolve().parent
    forbidden = [root / "held.json", root / "score.json"]
    if any(p.exists() for p in forbidden):
        raise SystemExit("prospective packet contains held or score output")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        commission = td / "commissioning.json"
        forecast = td / "forecast.json"
        subprocess.run([sys.executable, str(root / "apparatus/commission.py"), "--output", str(commission)], check=True)
        subprocess.run([sys.executable, str(root / "forecast.py"), "--commissioning", str(commission), "--output", str(forecast)], check=True, cwd=root)
        checks = {
            "commissioning_reproducible": sha(commission) == sha(root / "commissioning.json"),
            "forecast_reproducible": sha(forecast) == sha(root / "forecast.json"),
            "no_held_or_score": True,
            "audit_pass": json.loads((root / "forecast-audit.json").read_text())["pass"],
            "thirteen_labels": len(json.loads((root / "forecast.json").read_text())["labels"]) == 13,
        }
    receipt = {"study": "LAW-0026", "phase": "prospective freeze", "checks": checks,
               "pass": all(checks.values())}
    (root / "freeze-verification.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))
    if not receipt["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

