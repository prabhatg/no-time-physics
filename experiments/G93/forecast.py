"""Analytic spectrum and comoving phase; no packet dynamics."""
import argparse
import csv
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def table(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,rows[0],lineterminator="\n");w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".17g") if isinstance(v,float) else v for k,v in row.items()})


def imported():
    with (ROOT/"T28_calibration.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    materials=[]
    for target in (0.1,0.2):
        match=[r for r in rows if abs(float(r["theta"])-target)<1e-12]
        if len(match)!=1: raise ValueError(f"T28 calibration ambiguous for {target}")
        r=match[0]; c,s=float(r["cos"]),float(r["sin"])
        theta=math.atan2(s,c)
        if not (abs(theta-float(r["theta_fit"]))<1e-10 and
                abs(c*c+s*s-1)<1e-10 and abs(s*s-float(r["rest_p_L"]))<1e-10 and
                abs(2*s*c-float(r["rest_Q"]))<1e-10):
            raise ValueError(f"T28 calibration mismatch for {r['material']}")
        materials.append((r["material"],theta))
    return materials


def forecast(mat,parent,scale,k,v_target,family,label):
    th=parent*scale
    if k is None:
        k=math.asin(math.tan(th)*v_target/math.sqrt(1-v_target*v_target))
    # arctan2 form retains accuracy near the band origin.
    c=math.cos(th)*math.cos(k)
    sin_omega=math.hypot(math.sin(th),math.cos(th)*math.sin(k))
    omega=math.atan2(sin_omega,c)
    v=math.cos(th)*math.sin(k)/sin_omega
    mu=omega-k*v
    ratio=mu/th
    lorentz=math.sqrt(1-v*v)
    return dict(case=label,family=family,material=mat,parent_theta=parent,scale=scale,
                theta=th,k=k,target_v=v_target if v_target is not None else "",
                omega=omega,v=v,mu=mu,R=ratio,lorentz=lorentz,delta_R=ratio-lorentz)


def rows():
    data=[]
    materials=imported()
    for i,(mat,th) in enumerate(materials,1):
        for v in (0.,.4,.6,.8):
            data.append(forecast(mat,th,1.,None,v,"fixed_v",f"M{i}_s1_v{round(v*10)}"))
        for power in (1,2,3):
            data.append(forecast(mat,th,2.**-power,None,.8,"fixed_v",f"M{i}_s{2**power}_v8"))
    mat,th=materials[1]
    for power in (0,1,2,3):
        scale=2.**-power
        data.append(forecast(mat,th,scale,scale*th*4/3,None,"fixed_ratio",f"M2_ratio_s{2**power}"))
    data.append(forecast(mat,th,1.,None,-.8,"reversal","M2_s1_vminus8"))
    return data


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    table(p.parse_args().out,rows())
