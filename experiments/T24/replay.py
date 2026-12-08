"""Clean replay of the isolated calibration and held-out stationary networks."""
from pathlib import Path
import csv
import hashlib
import math
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent


def compare(reference, candidate):
    with reference.open() as a,candidate.open() as b:
        ra,rb=list(csv.reader(a)),list(csv.reader(b))
    if len(ra)!=len(rb) or ra[0]!=rb[0]:
        raise ValueError(reference.name+" dimensions")
    for n,(left,right) in enumerate(zip(ra[1:],rb[1:]),2):
        if len(left)!=len(right):
            raise ValueError(reference.name+" fields")
        for u,v in zip(left,right):
            if u==v:
                continue
            try:
                close=math.isclose(float(u),float(v),rel_tol=1e-10,abs_tol=1e-10)
            except ValueError:
                close=False
            if not close:
                raise ValueError(f"{reference.name}:{n}: {u} vs {v}")


def main():
    for name in ("protocol.sha256","lock.sha256"):
        for line in (ROOT/name).read_text().splitlines():
            expected,filename=line.split()
            if hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()!=expected:
                raise ValueError("Frozen evidence changed: "+filename)
    with tempfile.TemporaryDirectory() as dest:
        out=Path(dest)
        for args in (["run.py","predict","--out",dest],
                     ["run.py","score","--lock",dest,"--out",dest],["exact.py","--out",str(out/"exact.csv")]):
            subprocess.run([sys.executable,str(ROOT/args[0]),*args[1:]],check=True)
        for p in out.glob("*.csv"):
            if p.name=="exact.csv":
                assert p.read_bytes()==(ROOT/p.name).read_bytes()
            else:
                compare(ROOT/p.name,p)
        assert ET.parse(out/"T24.svg").getroot().tag.endswith("svg")
        exact={r["network"]:r for r in csv.DictReader((out/"exact.csv").open())}
        from fractions import Fraction
        for row in csv.DictReader((out/"networks.csv").open()):
            assert abs(float(row["T"])-float(Fraction(exact[row["network"]]["T_"+row["world"]])))<1e-10
        print("Clean replay passed; byte-identical products:", all(p.read_bytes()==(ROOT/p.name).read_bytes()
                                                                  for p in out.iterdir()))


if __name__=="__main__":
    main()
