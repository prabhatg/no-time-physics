"""Replay the sealed T12 selection, post-selection scoring and independent checks."""
import csv
import hashlib
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from xml.etree.ElementTree import parse


ROOT = Path(__file__).resolve().parent
ENV = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
       "MKL_NUM_THREADS": "1", "MPLBACKEND": "Agg", "PYTHONDONTWRITEBYTECODE": "1"}


def check_table(expected, actual):
    with expected.open(newline="") as saved, actual.open(newline="") as new:
        saved_rows, fresh_rows = csv.reader(saved), csv.reader(new)
        for i, (left, right) in enumerate(zip(saved_rows, fresh_rows, strict=True), 1):
            for a, b in zip(left, right, strict=True):
                if a == b:
                    continue
                try:
                    if math.isclose(float(a), float(b), abs_tol=1e-9, rel_tol=1e-9):
                        continue
                except ValueError:
                    pass
                raise ValueError(f"{expected.name}, row {i}: {a!r} differs from {b!r}")


def run(*args):
    subprocess.run([sys.executable, *args], env=ENV, check=True)


def main():
    for line in (ROOT / "manifest.sha256").read_text().splitlines():
        expected, rel = line.split("  ", 1)
        if hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Reference checksum differs for {rel}")
    with tempfile.TemporaryDirectory(prefix="T12-replay-") as workspace:
        out = Path(workspace)
        run(ROOT / "run.py", "select", "--out", out)
        run(ROOT / "run.py", "score", "--lock", out / "locked.csv", "--out", out)
        tables = ("calibration", "selection_A_only", "locked", "readings", "density", "primary", "checks")
        for name in tables:
            check_table(ROOT / (name + ".csv"), out / (name + ".csv"))
        if not parse(out / "T12.svg").getroot().tag.endswith("}svg"):
            raise ValueError("Unreadable figure")
        print("Seven primary tables matched, and the figure regenerated.", flush=True)
        run(ROOT / "certificate/certify.py", "--routes", ROOT / "locked.csv", "--out", out / "bounds.csv")
        if (ROOT / "certificate/bounds.csv").read_bytes() != (out / "bounds.csv").read_bytes():
            raise ValueError("Exact rational crossing certificate differs")
        run(ROOT / "audit/analyzer_audit.py", "--input", ROOT, "--out", out / "audit")
        for name in ("analyzer_probabilities.csv", "audit_checks.csv"):
            check_table(ROOT / "audit" / name, out / "audit" / name)


if __name__ == "__main__":
    main()
