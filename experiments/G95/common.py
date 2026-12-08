import csv
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
N=12
K=1024
M=256
RULES=("common","material_only","fixed_medium")


def rows(p):
    with p.open() as f:return list(csv.DictReader(f))


def write(out,name,r):
    with (out/name).open("w",newline="") as s:
        w=csv.DictWriter(s,fieldnames=list(r[0]),lineterminator="\n")
        w.writeheader();w.writerows(r)


def periods():
    p={}
    for r in rows(HERE/"G92_standards.csv"):
        estimate=F(24,int(r["returned"])-int(r["emitted"]))
        assert estimate.denominator==1
        key=r["material"]
        if key in p:assert p[key]==estimate
        p[key]=int(estimate)
    return p
