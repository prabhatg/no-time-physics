"""Quaternion lift forecast: q=(w,v) represents w I-i v.sigma."""
import argparse
import math
import numpy as np
from util import ROOT, rows, write


def mul(q, p):
    return np.r_[q[0]*p[0]-q[1:]@p[1:], q[0]*p[1:]+p[0]*q[1:]+np.cross(q[1:],p[1:])]


def inverse(q):
    return q*np.array([1,-1,-1,-1])


def arm(word, areas):
    q=np.array([1.,0,0,0])
    for label in word.split():
        tag=label.lstrip("-")
        a=areas[tag[0]]*(-1 if label.startswith("-") else 1)
        step=np.zeros(4)
        step[0]=math.cos(a)
        step[1+"xyz".index(tag[1])]=math.sin(a)
        q=mul(step,q)
    return q


def canonical(q):
    first=next(v for v in q if abs(v)>1e-12)
    return q if first>0 else -q


def rotation(q):
    basis=np.eye(3)
    return np.column_stack([mul(mul(q,np.r_[0.,v]),inverse(q))[1:] for v in basis])


def coherence(a,b,s,overlap):
    w=mul(inverse(b),a)
    return overlap*(w[0]-1j*(w[1:]@s))


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    areas={r["material"]:math.atan2(float(r["sin"]),float(r["cos"])) for r in rows(ROOT/"T28_calibration.csv")}
    results=[]; maps=[]
    for config in rows(ROOT/"cases.csv"):
        a,b=arm(config["arm_A"],areas),arm(config["arm_B"],areas)
        s=np.array([float(config[k]) for k in ("sx","sy","sz")]); overlap=float(config["marker_overlap"])
        gamma=coherence(a,b,s,overlap)
        rival=coherence(canonical(a),canonical(b),s,overlap)
        for label,q in (("A",a),("B",b)):
            m=rotation(q)
            maps.append(dict(case=config["case"],arm=label,**{f"R{i}{j}":m[i,j] for i,j in np.ndindex(3,3)},
                            **dict(zip(("sx","sy","sz"),m@s))))
        for k in range(8):
            phase=np.exp(1j*k*np.pi/4)
            p=(1+(phase*gamma).real)/2
            results.append(dict(case=config["case"],phase_index=k,p_plus=p,p_minus=1-p,
                                gamma_real=gamma.real,gamma_imag=gamma.imag,visibility=abs(gamma),
                                canonical_plus=(1+(phase*rival).real)/2))
    write(out/"forecast.csv",results)
    write(out/"forecast_maps.csv",maps)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=type(ROOT),default=ROOT)
    main(p.parse_args().out)
