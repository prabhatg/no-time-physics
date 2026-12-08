"""Regenerate spectral locks and independently score the position-resolved instrument."""
import csv
import gzip
import hashlib
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from itertools import zip_longest
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent


def compare(a,b):
    op=gzip.open if a.suffix==".gz" else open
    with op(a,"rt") as left,op(b,"rt") as right:
        x,y=csv.reader(left),csv.reader(right)
        if next(x)!=next(y): raise ValueError("Header mismatch: "+a.name)
        for n,(ra,rb) in enumerate(zip_longest(x,y),2):
            if ra is None or rb is None or len(ra)!=len(rb): raise ValueError("Table size: "+a.name)
            for va,vb in zip(ra,rb):
                if va==vb: continue
                try: close=math.isclose(float(va),float(vb),abs_tol=1e-10,rel_tol=1e-10)
                except ValueError: close=False
                if not close: raise ValueError(f"{a.name}:{n} {va} vs {vb}")

def main():
    for name in ("protocol.sha256","provenance.sha256","lock.sha256"):
        for line in (ROOT/name).read_text().splitlines():
            want,path=line.split()
            assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==want
    with tempfile.TemporaryDirectory() as tmp:
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
        for args in (["forecast.py","--out",tmp],["score.py","--lock",tmp,"--out",tmp]):
            subprocess.run([sys.executable,"-B",str(ROOT/args[0]),*args[1:]],env=env,check=True)
        files=list(Path(tmp).iterdir())
        for f in files:
            if f.suffix in (".gz",".csv"): compare(ROOT/f.name,f)
            if f.suffix==".svg": assert ET.parse(f).getroot().tag.endswith("svg")
        print("Fresh replay passed; all generated files byte-identical:",
              all(f.read_bytes()==(ROOT/f.name).read_bytes() for f in files))

if __name__=="__main__":
    main()
