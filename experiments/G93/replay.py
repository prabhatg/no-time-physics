"""Replay G93 and verify T28 provenance from raw independent analyzer intensities."""
import csv
import hashlib
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent


def raw_fit():
    with (ROOT/"T28_bench.csv").open(newline="") as f:
        bench=list(csv.DictReader(f))
    with (ROOT/"T28_calibration.csv").open(newline="") as f:
        out=list(csv.DictReader(f))
    for row in out:
        values={}
        for r in bench:
            if r["material"]!=row["material"]: continue
            values[r["output"],r["input"]]=complex(float(r["real_plus"])-float(r["real_minus"]),
                float(r["imag_plus"])-float(r["imag_minus"]))
        c=(values["R","R"].real+values["L","L"].real)/2
        s=-(values["R","L"].imag+values["L","R"].imag)/2
        assert abs(c-float(row["cos"]))<1e-12
        assert abs(s-float(row["sin"]))<1e-12
        assert abs(math.atan2(s,c)-float(row["theta_fit"]))<1e-12


def compare(src,dst):
    def rows(p):
        with p.open(newline="") as f: return list(csv.reader(f))
    a,b=rows(src),rows(dst)
    if a[0]!=b[0] or len(a)!=len(b): raise ValueError(str(src))
    for i,(row,other) in enumerate(zip(a[1:],b[1:]),2):
        if len(row)!=len(other): raise ValueError(f"width changed {src}:{i}")
        for x,y in zip(row,other):
            if x==y: continue
            try: ok=math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=1e-8)
            except ValueError: ok=False
            if not ok: raise ValueError(f"{src}:{i} {x} vs {y}")


def main():
    for line in (ROOT/"frozen_files.sha256").read_text().splitlines():
        sha,name=line.split(maxsplit=1)
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
    raw_fit()
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        subprocess.run([sys.executable,"-B",str(ROOT/"forecast.py"),"--out",str(d/"predictions.csv")],check=True)
        compare(ROOT/"predictions.csv",d/"predictions.csv")
        subprocess.run([sys.executable,"-B",str(ROOT/"run.py"),"--out",str(d)],check=True)
        for name in ("packets.csv","trace.csv","refinement.csv","checks.csv","phase_sampling.csv"):
            compare(ROOT/name,d/name)
        assert ET.parse(d/"G93_phase.svg").getroot().tag.endswith("svg")
    print("Verified calibration provenance and raw fit, five packet output tables, forecasts and figure.")

if __name__=="__main__": main()
