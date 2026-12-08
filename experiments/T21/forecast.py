"""Exact signed word forecasts from two supplied, symmetric primitive rotations."""
import csv
from fractions import Fraction as F
from pathlib import Path

HELD = ("AB","BA","ABA.B","B.AABB","ABBAABABBAAB")
CONTROLS = ("A","B","...")
PRIMITIVES = {"A": (F(4,5), F(3,5)), "B": (F(12,13),F(5,13))}


def predict(word):
    s,u,v = F(1),F(0),F(0)
    for mark in word:
        if mark == ".":
            continue
        c,d = PRIMITIVES[mark]
        if mark == "A":
            s,u = c*s-d*u,d*s+c*u
        else:
            s,v = c*s-d*v,d*s+c*v
    assert s*s+u*u+v*v==1
    amps=(s,u,v)
    record=dict(word=word,s=s,u=u,v=v,p_S=s*s,p_A=u*u,p_B=v*v,Q_A=2*s*u,Q_B=2*s*v)
    for i,a in enumerate(amps):
        for j,b in enumerate(amps):
            # (s,-iu,-iv)(s,-iu,-iv)^†
            name='SAB'[i]+'SAB'[j]
            if i==0 and j>0:
                re,im=0,a*b
            elif j==0 and i>0:
                re,im=0,-a*b
            else:
                re,im=a*b,0
            record[name+'_re']=re
            record[name+'_im']=im
    return record


def write_forecast(out):
    rows=[predict(w) for w in HELD+CONTROLS]
    with out.open("w",newline="") as src:
        writer=csv.DictWriter(src,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out",type=Path,required=True)
    write_forecast(ap.parse_args().out)
