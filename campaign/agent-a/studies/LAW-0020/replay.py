"""Reproduce the independent streams in a clean temporary copy, verifying each file."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JOBS = [
    (["calibrate.py"], ["calibration.json"]),
    (["predict.py"], ["forecasts.json"]),
    (["commission_contacts.py", "contacts.json"], ["contacts.json"]),
    (["apparatus.py", "."], ["raw.json", "controls.json"]),
    (["score.py", "raw.json", "controls.json", "score.json"], ["score.json"]),
    (["plot.py"], ["figure.svg"]),
]

with tempfile.TemporaryDirectory(prefix="law-0020-replay-") as name:
    work = Path(name)
    for script in ROOT.glob("*.py"):
        if script.name != "replay.py":
            shutil.copyfile(script, work / script.name)
    for args, outputs in JOBS:
        subprocess.run([sys.executable, *args], cwd=work, check=True)
        for output in outputs:
            if (work / output).read_bytes() != (ROOT / output).read_bytes():
                raise SystemExit(f"FAIL {output}: bytes differ")
            print(f"PASS {output}")
