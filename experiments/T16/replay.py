"""Replay selection, scoring, independent benchmarks, and the exact nearby-root certificate."""
import csv
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def compare(reference, fresh, tolerance=1e-10):
    """Compare all fields numerically where possible; retain row identity and nonnumeric labels."""
    with reference.open(newline="") as a, fresh.open(newline="") as b:
        expected, got = list(csv.reader(a)), list(csv.reader(b))
    if len(expected) != len(got) or expected[0] != got[0]:
        raise ValueError(f"{reference.name}: table structure changed")
    for i, (s, t) in enumerate(zip(expected[1:], got[1:]), 2):
        if len(s) != len(t):
            raise ValueError(f"{reference.name}:{i}: column count changed")
        for j, (p, q) in enumerate(zip(s, t)):
            if p == q:
                continue
            try:
                equal = isclose(float(p), float(q), rel_tol=tolerance, abs_tol=tolerance)
            except ValueError:
                equal = False
            if not equal:
                raise ValueError(f"{reference.name}:{i}:{expected[0][j]}: {p} vs {q}")


def run(script, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1")
    subprocess.run([sys.executable, str(ROOT/script), *map(str, args)], env=env, check=True)


def main():
    with TemporaryDirectory(prefix="T16-replay-") as temp:
        out=Path(temp)
        run("select_routes.py", "--out", out)
        for name in ("locked", "calibration", "jacobian", "attempts", "selection_A_only"):
            compare(ROOT/f"{name}.csv",out/f"{name}.csv",1e-8)
        run("score_routes.py","--lock-dir",ROOT,"--out",out)
        for name in ("primary","checks","density","dark","analyzers","marginals","windows","readings"):
            compare(ROOT/f"{name}.csv",out/f"{name}.csv")
        if not (out/"T16.svg").is_file():
            raise ValueError("Missing score figure.")
        run("modal_audit/modal.py","--routes",ROOT/"locked.csv","--rates",0.5,"--out",out/"modal")
        run("modal_audit/compare.py","--primary",out/"density.csv","--modal",out/"modal"/"modal_matrices.csv")
        run("modal_audit/dark_control.py")
        run("certificate/certify.py","--routes",ROOT/"locked.csv","--out",out/"certificate")
        # The acceptance inequalities are assertions inside certify.py; compare the archived receipts too.
        for name in ("boxes","bounds","contraction"):
            compare(ROOT/"certificate"/f"{name}.csv",out/"certificate"/f"{name}.csv")
    print("T16 replay passed: route search, signed measurements, benchmarks and certificate.")


if __name__=="__main__":
    main()
