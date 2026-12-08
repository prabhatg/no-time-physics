"""A three-level energy ladder with independently countable gap tokens."""
import csv
import numpy as np
ID="T126"
CASES=[(n,c) for n in (4,7,10) for c in ("direct","echo")]
NAMES=("gap_8","gap_13","gap_5")
def worlds():return ("standard","shift12")
def ratios():
    with open("gap_census.csv") as f:
        census={r["transition"]:int(r["registered_cells"])/int(r["preparations"]) for r in csv.DictReader(f)}
    return np.array([0,census["B0-B1"],census["B0-B2"]])/census["A0-A1"]
def build(n,theta,case,world="standard",cut=0):
    energies=ratios()
    scale=1.12 if world=="shift12" else 1.
    v=np.ones(3,complex)/np.sqrt(3.)
    gates=[]
    for i in range(n):
        k=-1 if case=="echo" and i>=n//2 else 1
        gates.append({s:np.diag(np.exp(-1j*scale*energies*(.13+k*s*theta))) for s in (-1,1)})
    return v,gates
def decode(rho,n,case):
    return dict(zip(NAMES,(3*rho[1,0],3*rho[2,0],3*rho[2,1])))
