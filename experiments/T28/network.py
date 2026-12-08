"""Finite bank with explicit wiring. Coordinates label the graph builder, never event readiness."""
import csv
from pathlib import Path

CASES={"one_A":(1,False),"one_B":(1,False),"light":(9,False),
       "mass_A":(9,False),"mass_B":(9,False),"rest_A":(7,True),"rest_B":(7,True),
       "placement_AB":(2,False),"placement_BA":(2,False),
       "patterned":(10,False),"dark_interferometer":(3,False)}


def sites(level,ring):
    return range(5) if ring else range(-level,level+1,2)


def material(case,d,x):
    if case=="light":
        return "blank"
    if case in ("one_A","mass_A","rest_A"):
        return "A"
    if case in ("one_B","mass_B","rest_B"):
        return "B"
    if case.startswith("placement_"):
        if d==0:
            return "A"
        return case.split("_")[1][int(x>0)]
    if case=="patterned":
        return "B" if (d+(x+d)//2)%3==0 else "A"
    if d==0:
        return "H"
    if d==1:
        return "M"
    return "H" if x==0 else "blank"


def successor(x,out,ring):
    y=x+(1 if out==0 else -1)
    return y%5 if ring else y


def write_table(path,rows):
    with Path(path).open("w",newline="") as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".17g") if isinstance(v,float) else v for k,v in row.items()})
