"""Recompute with a fixed matrix-norm-estimator seed and audit against the retained primary run."""
import csv
from decimal import Decimal, InvalidOperation
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROUND_OFF_LIMIT = Decimal("1e-10")
NUMBER = re.compile(r"(?<![A-Za-z_])[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
INPUTS = ("input.json", "predecessor_record.json", "run.py", "finite.py", "impulse.py")
PHASE = ("import runpy,sys,numpy as np; np.random.seed(0); "
         "sys.argv=['run.py',sys.argv[1]]; runpy.run_path('run.py',run_name='__main__')")

def audit(name, original, repeated):
    differences=[]
    compared=0
    def compare_text(key, left, right):
        nonlocal compared
        if NUMBER.split(left) != NUMBER.split(right):
            raise ValueError(f"non-numerical content changed: {name} {key}")
        for i,(a,b) in enumerate(zip(NUMBER.findall(left),NUMBER.findall(right))):
            compared+=1
            if a==b: continue
            magnitude=abs(Decimal(a)-Decimal(b))
            if magnitude>ROUND_OFF_LIMIT:
                raise ValueError(f"numerical change exceeds tolerance: {name} {key} {a} versus {b}")
            differences.append({"field":key,"number":i,"original":a,"recomputed":b,"absolute_difference":str(magnitude)})
    if name.endswith(".csv"):
        with original.open() as x, repeated.open() as y:
            first,second=csv.DictReader(x),csv.DictReader(y)
            if first.fieldnames != second.fieldnames:
                raise ValueError(f"table fields changed in {name}")
            a,b=list(first),list(second)
        if len(a)!=len(b):raise ValueError(f"row count changed in {name}")
        for i,(left,right) in enumerate(zip(a,b)):
            for key in left:
                compare_text(f"row {i+1}/{key}",left[key],right[key])
    else:
        compare_text("report",original.read_text(),repeated.read_text())
    return {"exact_bytes":original.read_bytes()==repeated.read_bytes(), "numeric_values_compared":compared, "differences":differences}

def main():
    targets=(HERE/"original-targets.txt").read_text().splitlines()
    destination=HERE/"recomputed"
    destination.mkdir(exist_ok=True)
    env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1","OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1"}
    with tempfile.TemporaryDirectory() as tmp:
        run=Path(tmp)
        for name in INPUTS:shutil.copyfile(HERE/name,run/name)
        for phase in ("forecast","score"):
            subprocess.run([sys.executable,"-B","-c",PHASE,phase],cwd=run,env=env,check=True)
        report={}
        for name in targets:
            report[name]=audit(name,HERE/name,run/name)
            shutil.copyfile(run/name,destination/name)
        (destination/"comparison.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    main()
