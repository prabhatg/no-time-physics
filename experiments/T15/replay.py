"""Replay the fixed T14 lock on the T15 first-click detector."""
import csv
import hashlib
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent


def verify_manifest(name):
    for row in (ROOT/name).read_text().splitlines():
        digest,rel=row.split(maxsplit=1)
        actual=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        if actual!=digest:
            raise ValueError(f"Changed frozen input: {rel}")


def read(path):
    with path.open(newline="") as f:
        return list(csv.reader(f))


def compare_csv(a,b):
    aa,bb=read(a),read(b)
    if len(aa)!=len(bb) or aa[0]!=bb[0]:
        raise ValueError(f"Table structure changed: {a.name}")
    for i,(left,right) in enumerate(zip(aa[1:],bb[1:]),2):
        if len(left)!=len(right):
            raise ValueError(f"Row structure changed: {a.name} {i}")
        for header,x,y in zip(aa[0],left,right):
            if x==y:
                continue
            try:
                approx=math.isclose(float(x),float(y),rel_tol=1e-8,abs_tol=1e-9)
            except ValueError:
                approx=False
            if not approx:
                raise ValueError(f"Changed result: {a.name} row {i} {header}: {x} vs {y}")


def main():
    for manifest in ("protocol.sha256","T14_lock.sha256","frozen_files.sha256"):
        verify_manifest(manifest)
    with (ROOT/"T14_locked.csv").open() as f:
        original=list(csv.DictReader(f))
    with (ROOT/"routes.csv").open() as f:
        copied=list(csv.DictReader(f))
    assert len(original)==len(copied)==2
    assert all(all(src[col]==text for col,text in reduced.items())
               for src,reduced in zip(original,copied))
    with tempfile.TemporaryDirectory() as temp:
        out=Path(temp)
        subprocess.run([sys.executable,"-B",str(ROOT/"run.py"),"--out",str(out)],check=True)
        for name in ("far.csv","analyzers.csv","matrices.csv","tails.csv","diagnostics.csv",
                     "checks.csv","comparisons.csv","supplementary_dark.csv"):
            compare_csv(ROOT/name,out/name)
        assert ET.parse(out/"T15_first_click.svg").getroot().tag.endswith("svg")
        audit=ROOT/"modal_audit"
        rates=["--rates","0.25","0.5","1"]
        env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
        subprocess.run([sys.executable,"-B",str(audit/"modal.py"),"--routes",str(ROOT/"routes.csv"),
                        "--out",str(out/"modal"),*rates],env=env,check=True)
        for name in ("modal_matrices.csv","modal_summary.csv"):
            compare_csv(audit/name,out/"modal"/name)
        subprocess.run([sys.executable,"-B",str(audit/"compare.py"),"--primary",str(out/"matrices.csv"),
                        "--modal",str(out/"modal"/"modal_matrices.csv")],env=env,check=True)
        subprocess.run([sys.executable,"-B",str(audit/"dark_control.py")],env=env,check=True)
    print("Verified T14 lock, T15 frozen inputs, ten regenerated tables, modal checks and generated figure.")


if __name__=="__main__":
    main()
