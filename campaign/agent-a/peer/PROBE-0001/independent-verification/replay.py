"""Rebuild the published verification against the three immutable Git revisions."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import numpy as np

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
sources=p.add_mutually_exclusive_group(required=True)
sources.add_argument("--repo",type=Path,help="checkout with origin access to prabhatg/no-time-physics")
sources.add_argument("--inputs",type=Path,help="previous materialize.py output with inputs/, reveal/, a/")
args=p.parse_args()
os.environ["OPENBLAS_NUM_THREADS"]="1"
if np.__version__!="2.5.5":
    p.error("Reference replay uses NumPy 2.5.5; see result.md for alternate runtime comparison")


def compare(a,b,path):
    if isinstance(a,float):
        if not math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-10):
            raise ValueError((path,a,b))
    elif isinstance(a,dict):
        assert a.keys()==b.keys(),path
        for k in a: compare(a[k],b[k],path+"."+k)
    elif isinstance(a,list):
        assert len(a)==len(b),path
        for i,(u,v) in enumerate(zip(a,b)): compare(u,v,path+f"[{i}]")
    else:
        assert a==b,path

def run(file,*params,out=None):
    subprocess.run([sys.executable,root/file,*params],stdout=out,check=True)

with tempfile.TemporaryDirectory(prefix="probe-0001-a-") as tmp:
    data=Path(tmp)
    if args.repo:
        run("materialize.py",args.repo,data)
    else:
        for sub in ("inputs","reveal","a"):
            shutil.copytree(args.inputs/sub,data/sub,ignore=shutil.ignore_patterns("inputs") if sub=="a" else None)
    with (data/"integrity.json").open("w") as fil:
        run("verify_integrity.py",data,out=fil)
    run("verify_score.py","--inputs",data/"inputs","--outcomes",data/"reveal/outcomes.json",
        "--hidden",data/"reveal/hidden-settings.json","--forecasts",data/"reveal/forecast.json",
        data/"a/primary-forecast.json",data/"a/sublevel-forecast.json","--output",data/"score.json",
        "--replicates",data/"observations.npy")
    run("paired.py",data,data/"observations.npy",data/"paired.json")
    for filename in ("integrity.json","score.json","paired.json"):
        reference=json.loads((root/"reference"/filename).read_text())
        replay=json.loads((data/filename).read_text())
        compare(reference,replay,filename)
        print("PASS",filename)
