"""Shared frozen specimen definitions and table I/O."""
import csv
from pathlib import Path

N=96
DEPTH=19
CASES={"approach":(30,54,"blank","blank",True),"approach_off":(30,54,"blank","blank",False),
       "diverge":(54,30,"blank","blank",True),"rotating":(30,54,"A","B",True),
       "rotating_off":(30,54,"A","B",False)}


def save(path,rows):
    with Path(path).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:format(float(x),'.16g') if isinstance(x,float) else x for k,x in r.items()})
