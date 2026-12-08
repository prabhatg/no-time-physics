"""Independently recompute fine-bin tables and verify real values and decisions."""
import csv
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
ABS_TOL=2e-12
NUMERIC={
    'bins.csv':{'physical_home','predicted_home','complex_error','mean_rival_error'},
    'scores.csv':{'minimum','maximum','weighted_mean','rival_min','rival_max'},
}

def compare(file, new):
    with (ROOT/file).open(newline='') as read_a, new.open(newline='') as read_b:
        a,b=csv.DictReader(read_a),csv.DictReader(read_b)
        if a.fieldnames!=b.fieldnames:
            raise ValueError(f'{file}: schema changed')
        ref=list(a)
        check=list(b)
    if len(ref)!=len(check):
        raise ValueError(f'{file}: row count changed')
    largest=0.
    for index,(old,cur) in enumerate(zip(ref,check),2):
        for name,expected in old.items():
            actual=cur[name]
            if name not in NUMERIC[file] or expected=='' or actual=='':
                if expected!=actual:
                    raise ValueError(f'{file}:{index} {name}: expected {expected}, found {actual}')
                continue
            x,y=float(expected),float(actual)
            delta=abs(x-y)
            if not (math.isfinite(x) and math.isfinite(y) and delta<=ABS_TOL):
                raise ValueError(f'{file}:{index} {name}: {x} versus {y}')
            if name in ('complex_error','mean_rival_error') and (x<.01)!=(y<.01):
                raise ValueError(f'{file}:{index} {name}: threshold decision changed')
            if name=='physical_home' and (x>=1e-6)!=(y>=1e-6):
                raise ValueError(f'{file}:{index} {name}: home-mass eligibility changed')
            largest=max(largest,delta)
    print(f'{file}: {len(ref)} rows verified, maximum numeric deviation {largest:.3g}')

with TemporaryDirectory(prefix='T111-half-bins-') as scratch:
    output=Path(scratch)
    subprocess.run([sys.executable,str(ROOT/'audit.py'),'--output-dir',str(output)],check=True)
    for file in NUMERIC:
        compare(file,output/file)
