"""Portable locked-table I/O, reports and numerical-check helpers."""
import argparse,csv,hashlib,json,math,os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def args():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,default=ROOT)
    p.add_argument("--forecast",type=Path,default=ROOT)
    a=p.parse_args(); a.out.mkdir(exist_ok=True,parents=True)
    return a
def save(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:format(float(v),".16g") if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
def load(path):
    with path.open() as f: return list(csv.DictReader(f))
def check(rows,scope,name,v,cond,limit):
    passed=v<limit if cond=="<" else v>limit
    rows.append(dict(scope=scope,test=name,value=v,relation=cond,limit=limit,passed=int(passed)))
def done(out,rows):
    save(out/"checks.csv",rows)
    print(f"{sum(r['passed'] for r in rows)}/{len(rows)} checks passed")
    for r in rows:
        if not r["passed"]: print("Frozen miss:",r)
def plot():
    import matplotlib
    matplotlib.use('Agg')
    matplotlib.rcParams["svg.hashsalt"]="fixed-research-output"
    import matplotlib.pyplot as plt
    return plt
def figure(fig,out):
    fig.savefig(out/"figure.svg",metadata={'Date':None})
def binary_entropy(p):
    if p<=1e-15 or p>=1-1e-15: return 0.
    return -p*math.log(p)-(1-p)*math.log1p(-p)
def entropy(probs):
    a=np.asarray(probs,dtype=float)
    a=a[a>1e-14]
    return float(-(a*np.log(a)).sum())
