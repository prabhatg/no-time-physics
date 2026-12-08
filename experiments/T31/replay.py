"""Verify frozen dependencies, reconstruct the bypass calibrations, and regenerate T31."""
import csv
import hashlib
from math import atan2,isclose
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent


def records(p):
    with p.open(newline="") as f: return list(csv.DictReader(f))


def raw_check():
    bench=records(ROOT/"T28_bench.csv")
    for r in records(ROOT/"T28_calibration.csv"):
        amplitudes={}
        for b in bench:
            if b["material"]!=r["material"]: continue
            amplitudes[b["output"],b["input"]]=complex(float(b["real_plus"])-float(b["real_minus"]),
                                             float(b["imag_plus"])-float(b["imag_minus"]))
        c=(amplitudes["R","R"]+amplitudes["L","L"]).real/2
        s=-(amplitudes["R","L"]+amplitudes["L","R"]).imag/2
        assert abs(c-float(r["cos"]))<1e-12 and abs(s-float(r["sin"]))<1e-12
        assert abs(atan2(s,c)-float(r["theta_fit"]))<1e-12


def compare(path,a,b):
    def read(root):
        with (root/path).open(newline="") as stream: return list(csv.reader(stream))
    aa,bb=read(a),read(b)
    assert aa[0]==bb[0] and len(aa)==len(bb),path
    for i,(x,y) in enumerate(zip(aa[1:],bb[1:]),2):
        assert len(x)==len(y),f"{path} {i}"
        for j,(p,q) in enumerate(zip(x,y)):
            if p==q: continue
            try: ok=isclose(float(p),float(q),rel_tol=1e-7,abs_tol=1e-8)
            except ValueError: ok=False
            if not ok: raise ValueError(f"{path} row {i} {aa[0][j]}: {p} vs {q}")


def main():
    for line in (ROOT/"frozen_files.sha256").read_text().splitlines():
        sha,name=line.split(maxsplit=1)
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
    raw_check()
    env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        for script in ("predict.py","run.py"):
            subprocess.run([sys.executable,"-B",str(ROOT/script),"--out",str(d)],env=env,check=True)
        for name in ("predictions.csv","tag_calibration.csv","readings.csv","comparison.csv","checks.csv"):
            compare(name,ROOT,d)
        assert ET.parse(d/"T31_tags.svg").getroot().tag.endswith("svg")
    print("Verified T28 raw bench, G93 inputs, both Ramsey calibrations, forecasts, score tables and figure.")


if __name__=="__main__": main()
