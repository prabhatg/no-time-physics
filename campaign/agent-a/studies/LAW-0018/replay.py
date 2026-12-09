"""Repeat the single frozen LAW-0018 simulation in a temporary directory."""
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parent
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["PYTHONDONTWRITEBYTECODE"]="1"


def compare(x,y,path):
    if isinstance(x,float):
        assert math.isclose(x,y,abs_tol=1e-10,rel_tol=1e-12),(path,x,y)
    elif isinstance(x,dict):
        assert x.keys()==y.keys(),path
        for k in x: compare(x[k],y[k],path+"."+k)
    elif isinstance(x,list):
        assert len(x)==len(y),path
        for i,(u,v) in enumerate(zip(x,y)): compare(u,v,path+f"[{i}]")
    else: assert x==y,path


with tempfile.TemporaryDirectory(prefix="phase-hold-replay-") as tmp:
    dest=Path(tmp)
    for name in ("design.json","apparatus.py","predict.py","score.py","commission.py","verify_ledger.py","phase_readings.py","plot.py"):
        shutil.copyfile(root/name,dest/name)
    def run(script,*args,stdout=None):
        subprocess.run([sys.executable,script,*args],cwd=dest,stdout=stdout,check=True)
    run("commission.py","--out","calibration.json")
    run("predict.py","--out","forecasts.json")
    run("apparatus.py","--settings","design.json","--raw","raw.json","--ledger","ledger.npz")
    run("score.py","--raw","raw.json","--out","score.json")
    with (dest/"ledger-audit.json").open("w") as fd:
        run("verify_ledger.py","--settings","design.json","--raw","raw.json","--ledger","ledger.npz",stdout=fd)
    run("phase_readings.py","--raw","raw.json","--out","phase-readings.json")
    run("plot.py")
    for name in ("calibration.json","forecasts.json","raw.json","ledger-audit.json","score.json","phase-readings.json"):
        compare(json.loads((root/name).read_text()),json.loads((dest/name).read_text()),name)
        print("PASS",name)
    assert (dest/"figure.svg").read_bytes()==(root/"figure.svg").read_bytes(),"figure.svg"
    print("PASS figure.svg (byte-identical)")
    assert (dest/"ledger.npz").read_bytes()==(root/"ledger.npz").read_bytes(),"ledger.npz"
    print("PASS ledger.npz (byte-identical 7,680,000 issue records)")
