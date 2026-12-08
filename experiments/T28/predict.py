"""Forecast by explicit history enumeration; there is no event scheduler here."""
import argparse
import cmath
import csv
import hashlib
import math
from pathlib import Path
from calibrate import bench
from network import CASES,sites,material,successor,write_table

HERE=Path(__file__).resolve().parent


def readout(r,l):
    p=abs(r)**2+abs(l)**2
    cross=l*r.conjugate()
    return dict(R_re=r.real,R_im=r.imag,L_re=l.real,L_im=l.imag,P_R=abs(r)**2,P_L=abs(l)**2,P=p,
                cross_re=cross.real,cross_im=cross.imag,raw_Q=-2*cross.imag,
                X=2*cross.real/p if p>=1e-24 else None,Q=-2*cross.imag/p if p>=1e-24 else None,
                Z=(abs(r)**2-abs(l)**2)/p if p>=1e-24 else None,
                relative_phase=cmath.phase(cross) if abs(cross)>=1e-14 else None)


def predict(out):
    out.mkdir(parents=True,exist_ok=True)
    bench(out)
    with (out/"bench.csv").open() as f:
        coins={(r["material"],"RL".index(r["output"]),"RL".index(r["input"])):
               complex(float(r["measured_re"]),float(r["measured_im"])) for r in csv.DictReader(f)}
    rows=[]
    for case,(depth,ring) in CASES.items():
        # Each history retains its own amplitude; no histories are combined before the exit.
        histories=[(x,0,complex(1/math.sqrt(5) if ring else 1))
                   for x in sites(0,ring)]
        for d in range(depth):
            histories=[(successor(x,k,ring),k,a*coins[material(case,d,x),k,j])
                       for x,j,a in histories for k in (0,1)]
        for x in sites(depth,ring):
            hist=[[a for y,k,a in histories if y==x and k==j] for j in (0,1)]
            r,l=(sum(amp,0j) for amp in hist)
            prob_r,prob_l=(sum(abs(a)**2 for a in amp) for amp in hist)
            rows.append(dict(case=case,x=x,**readout(r,l),histories_R=len(hist[0]),histories_L=len(hist[1]),
                             classical_R=prob_r,classical_L=prob_l,classical_P=prob_r+prob_l,count_P=None))
    for row in rows:
        if row['case'].startswith('placement_'):
            row['count_P']=sum(r['P'] for r in rows if r['case'].startswith('placement_') and
                               r['x']==row['x'])/2
    write_table(out/'forecast.csv',rows)
    names=['calibration.csv','bench.csv','forecast.csv']
    (out/'lock.sha256').write_text(''.join(f"{hashlib.sha256((out/n).read_bytes()).hexdigest()}  {n}\n"
                                           for n in names))
    print(f"Locked {len(rows)} detector forecasts.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    predict(ap.parse_args().out)
