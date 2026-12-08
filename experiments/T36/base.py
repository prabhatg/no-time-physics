"""CSV helpers shared within this standalone experiment."""
from pathlib import Path
import csv, hashlib, json, math, sys
ROOT=Path(__file__).resolve().parent
def save(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator="\n");w.writeheader()
        for r in rows: w.writerow({k:format(v,'.16g') if isinstance(v,float) else v for k,v in r.items()})
def load(p):
    with p.open() as f:return list(csv.DictReader(f))
def check(data,name,x,op,y):
    ok={"<":lambda:x<y,">":lambda:x>y,"=":lambda:x==y}[op]()
    data.append(dict(test=name,value=x,relation=op,limit=y,passed=int(ok)))
