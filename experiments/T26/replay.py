"""Reproduce frozen exact finite-coupling forecasts and all T26 numerical cases."""
import csv
from hashlib import sha256
from math import isclose
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent


def compare(ref,actual):
    with ref.open(newline="") as s: a=list(csv.reader(s))
    with actual.open(newline="") as s: b=list(csv.reader(s))
    if len(a)!=len(b) or a[0]!=b[0]:
        raise ValueError(f"Changed table {ref.name}")
    for i,(x,y) in enumerate(zip(a[1:],b[1:]),2):
        if len(x)!=len(y): raise ValueError(f"Changed width {ref.name}, row {i}")
        for j,(old,new) in enumerate(zip(x,y)):
            if old==new: continue
            try:
                ok=isclose(float(old),float(new),abs_tol=1e-9,rel_tol=1e-8)
            except ValueError:
                ok=False
            if not ok: raise ValueError(f"{ref.name}, row {i}, {a[0][j]}: {old} vs {new}")


def main():
    for row in (ROOT/"frozen_files.sha256").read_text().splitlines():
        digest,name=row.split(maxsplit=1)
        assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)
        for cmd in ("exact.py","run.py"):
            subprocess.run([sys.executable,"-B",str(ROOT/cmd),"--out",str(out)],check=True)
        for name in ("exact_forecast.csv","exact_witness.csv"):
            assert (ROOT/name).read_bytes()==(out/name).read_bytes(),name
        for name in ("calibration.csv","weak_benchmarks.csv","readings.csv","ports.csv",
                     "amplitudes.csv","positivity.csv","checks.csv"):
            compare(ROOT/name,out/name)
        assert ET.parse(out/"T26_fringe.svg").getroot().tag.endswith("svg")
    print("Verified both exact tables, seven numerical tables and figure structure.")


if __name__=="__main__": main()
