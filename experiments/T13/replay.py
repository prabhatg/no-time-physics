"""Verify the T13 archive, repeat the sealed comparison, and check the exact local root."""
import argparse
import csv
import hashlib
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent
ENV = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
       "MKL_NUM_THREADS": "1", "MPLBACKEND": "Agg", "PYTHONDONTWRITEBYTECODE": "1"}


def run(*args):
    subprocess.run([sys.executable, *args], check=True, env=ENV)


def compare_csv(reference, replayed):
    with reference.open(newline="") as old, replayed.open(newline="") as new:
        for row, (left, right) in enumerate(zip(csv.reader(old), csv.reader(new), strict=True), 1):
            for a, b in zip(left, right, strict=True):
                if a == b:
                    continue
                try:
                    if math.isclose(float(a), float(b), abs_tol=1e-9, rel_tol=1e-9):
                        continue
                except ValueError:
                    pass
                raise ValueError(f"{reference.name}, row {row}: {a!r} differs from {b!r}")


def replay(full_search, formal):
    for line in (ROOT / "manifest.sha256").read_text().splitlines():
        expected, name = line.split("  ", 1)
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Reference checksum mismatch for {name}")
    with tempfile.TemporaryDirectory(prefix="T13-replay-") as workspace:
        out = Path(workspace)
        if full_search:
            run(ROOT / "run.py", "select", "--out", out)
            for name in ("locked", "attempts", "calibration", "selection_A_only", "jacobian"):
                compare_csv(ROOT / (name + ".csv"), out / (name + ".csv"))
            print("The A-only search reproduced the published route lock.", flush=True)
        run(ROOT / "run.py", "score", "--lock", ROOT / "locked.csv", "--out", out)
        for name in ("readings", "analyzers", "density", "primary", "checks"):
            compare_csv(ROOT / (name + ".csv"), out / (name + ".csv"))
        if not ElementTree.parse(out / "T13.svg").getroot().tag.endswith("}svg"):
            raise ValueError("Invalid replayed figure")
        for area, script in (("certificate", "certify.py"), ("audit", "independent_audit.py")):
            target = out / area
            command = [ROOT / area / script, "--out", target]
            if area == "audit":
                command += ["--input", ROOT]
            run(*command)
            saved = {p.name for p in (ROOT / area).glob("*.csv")}
            if {p.name for p in target.glob("*.csv")} != saved:
                raise ValueError(f"Different {area} table inventory")
            for name in sorted(saved):
                ref, new = ROOT / area / name, target / name
                if area == "certificate":
                    if ref.read_bytes() != new.read_bytes():
                        raise ValueError(f"Exact-arithmetic result changed: {name}")
                else:
                    compare_csv(ref, new)
        theory = ROOT / "formal"
        colors = subprocess.check_output([sys.executable, theory / "verify_coloring.py",
                                          ROOT / "locked.csv"], env=ENV)
        if colors != (theory / "coloring.csv").read_bytes():
            raise ValueError("Bipartite coloring check differs")
        if formal:
            run(theory / "check.py")
            lean = shutil.which("lean")
            if not lean:
                raise SystemExit("For --formal put the Lean 4.19.0 executable on PATH.")
            subprocess.run([lean, "Bipartite.lean"], cwd=theory, check=True, env=ENV)
        print("The locked scores, exact enclosures, independent analyzer tables and graph coloring reproduced.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locked-only", action="store_true",
                        help="score and certify the saved settings without repeating the parameter optimization")
    parser.add_argument("--formal", action="store_true", help="also run Z3 and Lean algebra checks")
    args = parser.parse_args()
    replay(not args.locked_only, args.formal)
