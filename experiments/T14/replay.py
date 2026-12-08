"""Reproduce T14's blinded selection and held-out score in a temporary directory."""
import csv
import hashlib
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_hashes():
    for manifest in ("protocol.sha256", "lock.sha256", "marginal_lock.sha256", "frozen_files.sha256"):
        for line in (ROOT/manifest).read_text().splitlines():
            expected, filename = line.split()
            if digest(ROOT/filename) != expected:
                raise ValueError(f"Frozen input differs: {filename}")

def compare_table(expected, current):
    with expected.open() as a, current.open() as b:
        x, y = list(csv.reader(a)), list(csv.reader(b))
    if len(x) != len(y) or x[0] != y[0]:
        raise ValueError(f"{expected.name}: table layout changed")
    for i,(reference,row) in enumerate(zip(x[1:],y[1:]),2):
        if len(reference)!=len(row):
            raise ValueError(f"{expected.name}:{i}: column count")
        for j,(old,new) in enumerate(zip(reference,row)):
            if old==new:
                continue
            try:
                ok = math.isclose(float(old),float(new),rel_tol=1e-8,abs_tol=1e-9)
            except ValueError:
                ok = False
            if not ok:
                raise ValueError(f"{expected.name}:{i} {x[0][j]} differs: {old} vs {new}")

def main():
    verify_hashes()
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        code=folder/"code"
        code.mkdir()
        for filename in ("run.py","apparatus.py"):
            shutil.copy2(ROOT/filename,code/filename)
        select=folder/"select"
        score=folder/"score"
        subprocess.run([sys.executable,str(code/"run.py"),"select","--out",str(select)],check=True)
        for name in ("locked.csv","marginal_lock.csv","calibration.csv","attempts.csv","jacobian.csv"):
            compare_table(ROOT/name,select/name)
        subprocess.run([sys.executable,str(code/"run.py"),"score","--lock",str(ROOT/"locked.csv"),
                        "--out",str(score)],check=True)
        for table in ("readings.csv","primary.csv","checks.csv","pair.csv","density.csv","analyzers.csv"):
            compare_table(ROOT/table,score/table)
        if ET.parse(score/"T14.svg").getroot().tag.split('}')[-1]!="svg":
            raise ValueError("Figure was not rendered")
        reference_identical = all(digest(ROOT/p.name)==digest(p) for d in (select,score)
                                  for p in d.iterdir())
        print("All checked tables reproduced; all generated files byte-identical:", reference_identical)

if __name__=="__main__":
    main()
