"""Run T19 cleanly in temporary folders and verify reference outputs."""
from pathlib import Path
import csv
import hashlib
import math
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent

def compare(path,output):
    with path.open() as a, output.open() as b:
        x,y=list(csv.reader(a)),list(csv.reader(b))
    if len(x)!=len(y) or x[0]!=y[0]:
        raise ValueError(path.name+" table shape changed")
    for i,(left,right) in enumerate(zip(x[1:],y[1:]),2):
        if len(left)!=len(right):
            raise ValueError(path.name+" column count changed")
        for v,w in zip(left,right):
            if v==w:
                continue
            try:
                ok=math.isclose(float(v),float(w),rel_tol=1e-10,abs_tol=1e-10)
            except ValueError:
                ok=False
            if not ok:
                raise ValueError(f"{path.name}:{i} {v} != {w}")

def main():
    expected, name=(ROOT/"protocol.sha256").read_text().split()
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected
    with tempfile.TemporaryDirectory() as folder:
        work=Path(folder)
        for args in (["predict","--out",str(work)],
                     ["score","--lock",str(work),"--out",str(work)]):
            subprocess.run([sys.executable,str(ROOT/"run.py"),*args],check=True)
        subprocess.run([sys.executable,str(ROOT/"verify_exact.py"),str(work)],check=True)
        for name in ("predictions.csv","predicted_density.csv","calibration.csv","count_oracle.csv","lock.sha256"):
            if (work/name).read_bytes()!=(ROOT/name).read_bytes():
                raise ValueError("Exact data differs for "+name)
        for name in ("timed_density.csv","timed_readings.csv","checks.csv"):
            compare(ROOT/name,work/name)
        assert ET.parse(work/"T19.svg").getroot().tag.endswith("svg")
        print("Clean replay passed; all generated files byte-identical:",
              all(f.read_bytes()==(ROOT/f.name).read_bytes() for f in work.iterdir()))

if __name__=="__main__":
    main()
