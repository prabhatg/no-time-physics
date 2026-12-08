"""Regenerate the immutable prediction, repeat transport, and verify the exact checks."""
import csv
from fractions import Fraction
import hashlib
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent


def compare(name,actual):
    with (ROOT/name).open(newline="") as f:
        a=list(csv.reader(f))
    with actual.open(newline="") as f:
        b=list(csv.reader(f))
    if len(a)!=len(b) or a[0]!=b[0]:
        raise ValueError(f"Table structure changed: {name}")
    for i,(xline,yline) in enumerate(zip(a[1:],b[1:]),2):
        if len(xline)!=len(yline):
            raise ValueError(f"Table width changed: {name}, row {i}")
        for j,(x,y) in enumerate(zip(xline,yline)):
            if x==y:
                continue
            try:
                consistent=isclose(float(x),float(y),rel_tol=1e-8,abs_tol=1e-9)
            except ValueError:
                consistent=False
            if not consistent:
                raise ValueError(f"{name}, row {i}, {a[0][j]}: {x} vs {y}")


def verify_reconstruction(calfile,forecast_path):
    # Reconstruct each gate using only the separate primitive output and fixed
    # gate class/branch, then independently compose the full state forecasts.
    import numpy as np
    rotations={}
    with calfile.open(newline="") as stream:
        for row in csv.DictReader(stream):
            j=1 if row["probe"]=="A" else 2
            s=np.copysign(np.sqrt(float(row["p"])),float(row["Q"]))
            c=np.sqrt(1-s*s)
            mat=np.eye(3,dtype=complex)
            mat[0,0]=mat[j,j]=c
            mat[0,j]=mat[j,0]=-1j*s
            rotations[row["probe"]]=mat
    rotations["."]=np.eye(3)
    worst=0.
    with forecast_path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            psi=np.array([1.,0.,0.],complex)
            for letter in row["word"]:
                psi=rotations[letter]@psi
            d=np.outer(psi,psi.conj())
            for i,src in enumerate("SAB"):
                for j,dst in enumerate("SAB"):
                    name=src+dst
                    exact=complex(float(Fraction(row[name+"_re"])),float(Fraction(row[name+"_im"])))
                    worst=max(worst,abs(d[i,j]-exact))
    if worst>1e-12:
        raise ValueError("Isolated-reading reconstruction failed")
    print(f"Isolated-reading reconstruction of all rational forecasts: max absolute error {worst:.3g}.")


def main():
    env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
    for row in (ROOT/"frozen_files.sha256").read_text().splitlines():
        expected,rel=row.split(maxsplit=1)
        assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==expected,rel
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        for name,target in (("forecast.py",d/"forecast.csv"),("run.py",d),
                            ("exact_triangle.py",d/"exact_triangle.csv")):
            subprocess.run([sys.executable,"-B",str(ROOT/name),"--out",str(target)],env=env,check=True)
        for name in ("forecast.csv","exact_triangle.csv"):
            assert (ROOT/name).read_bytes()==(d/name).read_bytes(),name
        for name in ("readings.csv","density.csv","calibration.csv","tails.csv","checks.csv"):
            compare(name,d/name)
        verify_reconstruction(d/"calibration.csv",d/"forecast.csv")
        assert ET.parse(d/"T21_transport.svg").getroot().tag.endswith("svg")
    print("Verified hashes, exact forecasts, five score tables, figure structure and exact triangle readings.")


if __name__=="__main__":
    main()
