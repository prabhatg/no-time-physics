"""Recompute a T07–T11 checkpoint in a temporary directory and compare its evidence."""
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


def check_manifest(root):
    for line in (root / "manifest.sha256").read_text().splitlines():
        expected, path = line.split("  ", maxsplit=1)
        actual = hashlib.sha256((root / path).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Saved file failed its checksum: {path}")


def same_field(left, right):
    if left == right:
        return True
    try:
        return math.isclose(float(left), float(right), rel_tol=1e-9, abs_tol=1e-9)
    except ValueError:
        return False


def compare_table(saved, replayed):
    with saved.open(newline="") as old, replayed.open(newline="") as new:
        old_rows, new_rows = list(csv.reader(old)), list(csv.reader(new))
    if len(old_rows) != len(new_rows) or old_rows[0] != new_rows[0]:
        raise ValueError(f"Different table structure in {saved.name}")
    for number, (left, right) in enumerate(zip(old_rows, new_rows, strict=True), 1):
        if len(left) != len(right) or not all(same_field(a, b) for a, b in zip(left, right)):
            raise ValueError(f"Different output in {saved.name}, row {number}: {left} / {right}")


def replay(root, formal):
    check_manifest(root)
    env = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
           "MKL_NUM_THREADS": "1", "MPLBACKEND": "Agg", "PYTHONDONTWRITEBYTECODE": "1"}
    with tempfile.TemporaryDirectory(prefix=root.name + "-") as tmp:
        out = Path(tmp)
        subprocess.run([sys.executable, root / "run.py", "--out", out], check=True, env=env)
        inputs = {"routes.csv"} if root.name == "T08" else set()
        tables = {p.name for p in root.glob("*.csv")} - inputs
        figures = {p.name for p in root.glob("*.svg")}
        if {p.name for p in out.iterdir()} != tables | figures:
            raise ValueError("Generated files differ from the published output inventory")
        for name in sorted(tables):
            compare_table(root / name, out / name)
        for name in figures:
            if not ElementTree.parse(out / name).getroot().tag.endswith("}svg"):
                raise ValueError(f"Invalid generated figure: {name}")
        n = sum((root / name).read_bytes() == (out / name).read_bytes()
                for name in tables | figures)
        print(f"{root.name}: {len(tables)} tables matched, {len(figures)} figure(s) regenerated;"
              f" {n}/{len(tables | figures)} output files byte-identical", flush=True)
        if root.name == "T07":
            p = root / "certificate"
            subprocess.run([sys.executable, p / "certify.py", "--routes", root / "locked.csv",
                            "--out", out / "bounds.csv"], check=True, env=env)
            compare_table(p / "bounds.csv", out / "bounds.csv")
            print("T07: rational endpoint and separation inequalities verified")
    if formal and root.name == "T09":
        p = root / "formal"
        subprocess.run([sys.executable, p / "check.py"], check=True, env=env)
        lean = shutil.which("lean")
        if not lean:
            raise SystemExit("T09 --formal needs Lean 4.19.0 on PATH")
        subprocess.run([lean, "ClockRules.lean"], cwd=p, env=env, check=True)
    if formal and root.name == "T11":
        subprocess.run([sys.executable, root / "formal_check.py"], env=env, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("--formal", action="store_true", help="also run T09/T11 theorem checks")
    args = parser.parse_args()
    replay(args.experiment.resolve(), args.formal)
