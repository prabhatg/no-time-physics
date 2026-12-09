"""Rebuild Agent A's blind PROBE-0003 forecast from its allowlisted public Git inputs."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--repo",type=Path,required=True)
p.add_argument("--frozen",type=Path,required=True,help="exact public A forecast")
p.add_argument("--salt",type=Path,required=True,help="raw 32 bytes or hexadecimal public salt")
p.add_argument("--commitment",type=Path,required=True)
args=p.parse_args()
frozen=args.frozen.read_bytes(); document=json.loads(frozen)
salt=args.salt.read_bytes()
if len(salt)!=32:salt=bytes.fromhex(salt.decode().strip())
descriptor=json.loads(args.commitment.read_text())
frame=b"no-time-physics/PROBE-0003/Agent-A/case-forecast/v1\0"+salt+frozen
assert len(salt)==32 and hashlib.sha256(frame).hexdigest()==descriptor["commitment"]
sel={"d9232cc8a486075a294d4cf116a482024b712cc1":["prediction-inputs/"+name for name in
     ("README.md","derived-inputs.json","derived-draws.npz","raw-counts.json")],
     "1f49607081be372ac39d238794f3ac479fb681c4":["schema/prediction.schema.json","protocol.md"]}

def compare(a,b,key=""):
    if isinstance(a,dict):
        assert a.keys()==b.keys(),key
        for k in a: compare(a[k],b[k],key+"."+k)
    elif isinstance(a,list):
        assert len(a)==len(b),key
        for i,(j,k) in enumerate(zip(a,b)):compare(j,k,key+f"[{i}]")
    elif isinstance(a,float):
        assert math.isclose(a,b,abs_tol=2e-12,rel_tol=1e-12),(key,a,b)
    else: assert a==b,key

with TemporaryDirectory(prefix="probe3-blind-forecast-") as t:
    work=Path(t)
    inp=work/"inputs";inp.mkdir()
    for sha,paths in sel.items():
        exists=subprocess.run(["git","-C",args.repo,"cat-file","-e",sha+"^{commit}"],capture_output=True).returncode==0
        if not exists:
            subprocess.run(["git","-C",args.repo,"fetch","--quiet","--depth=1","--filter=blob:none","--no-tags","origin",sha],check=True)
        for rel in paths:
            path="campaign/agent-b/probes/PROBE-0003/"+rel
            data=subprocess.check_output(["git","-C",args.repo,"show",sha+":"+path])
            name=Path(rel).name
            assert hashlib.sha256(data).hexdigest()==document["calibration"]["input_sha256"][name],name
            (inp/name).write_bytes(data)
    for name in ("forecast_hold.py","spin_apparatus.py"):shutil.copyfile(root/name,work/name)
    subprocess.run([sys.executable,work/"forecast_hold.py"],env=dict(os.environ,OPENBLAS_NUM_THREADS="1"),check=True)
    compare(document,json.loads((work/"forecast-private.json").read_text()))
    print("PASS all six pinned calibration/contract hashes and A salted forecast commitment.")
    print("PASS twelve labels, 48 probabilities and SEs, both joint covariance matrices, both sets of nine issued cells.")
