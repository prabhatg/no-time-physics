"""Strictly one-link drift-kick-drift and exact matrix invariance audits."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def unpack(fixture):
    masses=[F(m) for _,m in sorted(fixture["nodes"])]
    springs=[F(k) for _,_,k in sorted(fixture["links"])]
    return masses,springs


def laplacian(q,springs):
    force=[F(0)]*len(q)
    for i,k in enumerate(springs):
        transfer=k*(q[i]-q[i+1])
        force[i]+=transfer
        force[i+1]-=transfer
    return force


def update(q,p,masses,springs,step,external=None):
    midpoint=[a+step*b/(2*m) for a,b,m in zip(q,p,masses,strict=True)]
    gradient=laplacian(midpoint,springs)
    if external is not None:
        gradient=[a-b for a,b in zip(gradient,external,strict=True)]
    p_next=[a-step*b for a,b in zip(p,gradient,strict=True)]
    q_next=[a+step*b/(2*m) for a,b,m in zip(midpoint,p_next,masses,strict=True)]
    return q_next,p_next


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True) if x and y)


def hessian(q,p,masses,springs,step):
    velocity=[v/m for v,m in zip(p,masses,strict=True)]
    correction=laplacian(velocity,springs)
    return laplacian(q,springs)+[v-step*step*f/(4*m)
                                for v,f,m in zip(velocity,correction,masses,strict=True)]


def energy(q,p,masses,springs,step=F(0)):
    return dot(q+p,hessian(q,p,masses,springs,step))/2


def canonical(a,b,n):
    return dot(a[:n],b[n:])-dot(a[n:],b[:n])


def matrix_audit(masses,springs,step):
    n=len(masses)
    identity=[[F(i==j) for i in range(2*n)] for j in range(2*n)]
    columns=[]
    for basis in identity:
        q,p=update(basis[:n],basis[n:],masses,springs,step)
        columns.append(q+p)
    metric_before=[hessian(b[:n],b[n:],masses,springs,step) for b in identity]
    metric_after=[hessian(b[:n],b[n:],masses,springs,step) for b in columns]
    return {
        "one_link": all(abs(i%n-j%n)<=1 or not value for j,column in enumerate(columns)
                        for i,value in enumerate(column)),
        "canonical": all(canonical(a,b,n)==canonical(x,y,n)
                         for i,a in enumerate(columns) for j,b in enumerate(columns)
                         for x,y in [(identity[i],identity[j])]),
        "shadow_metric": all(dot(a,metric_after[j])==metric_before[j][i]
                             for i,a in enumerate(columns) for j in range(2*n)),
        "angular": all(sum(column[n:])==int(j>=n) for j,column in enumerate(columns)),
    }


def forecast_case(fixture, pitch, refinements):
    masses,springs=unpack(fixture)
    n=len(masses)
    impulse=[F(i==fixture["impulse"]) for i in range(n)]
    static=[F(0)]*n
    for i in range(n-2,-1,-1):
        static[i]=static[i+1]+1/springs[i]
    force=[F(1)]+[F(0)]*(n-2)+[F(-1)]
    rest=[F(0)]*n
    predictions={}
    for r in refinements:
        step=pitch/r
        q,p=rest.copy(),impulse.copy()
        start=energy(q,p,masses,springs,step)
        original=energy(q,p,masses,springs)
        shadow_checks=angular_checks=0
        first_change=None
        samples={}
        for mark in range(1,5):
            for micro in range(r):
                q,p=update(q,p,masses,springs,step)
                shadow_checks+=energy(q,p,masses,springs,step)==start
                angular_checks+=sum(p)==1
                if mark==1 and micro==0:
                    first_change=energy(q,p,masses,springs)-original
            samples[str(mark)]={key:{"q":str(q[i]),"p":str(p[i])} for key,i in fixture["probes"].items()}
        eq_q,eq_p=update(static,rest,masses,springs,step,force)
        predictions[str(r)]={
            "steps":4*r,"data":samples,"static_compliance":str(static[0]-static[-1]),
            "static_equilibrium":eq_q==static and eq_p==rest,
            "shadow_checks":shadow_checks,"angular_checks":angular_checks,
            "first_physical_energy_change":str(first_change),
            "audit":matrix_audit(masses,springs,step),
        }
    return predictions


def chebyshev(x,n):
    previous,current=F(1),x
    for _ in range(1,n):
        previous,current=current,2*x*current-previous
    return current


def predict(packet):
    pitch=F(packet["pitch"])
    refs=packet["refinements"]
    forecasts={}
    permutation=0
    for fixture in packet["fixtures"]:
        trial=forecast_case(fixture,pitch,refs)
        # Independently reverse the input definition order and repeat the actual update.
        shuffled={**fixture,"nodes":fixture["nodes"][::-1],"links":fixture["links"][::-1]}
        permutation+=trial==forecast_case(shuffled,pitch,refs)
        forecasts[fixture["id"]]=trial
    bulk={}
    for mode in packet["modes"]:
        eigen=F(mode["spring_per_inertia"])*(2-mode["twice_cos_k"])
        bulk[mode["id"]]={str(r):str(chebyshev(1-(pitch/r)**2*eigen/2,r)) for r in refs}
    return {"boundaries":forecasts,"spectrum":bulk,"presentation_matches":permutation}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("public",type=Path)
    p.add_argument("predictions",type=Path)
    args=p.parse_args()
    report=predict(json.loads(args.public.read_text()))
    with args.predictions.open("x") as out:
        json.dump(report,out,sort_keys=True,separators=(",",":"),allow_nan=False)
        out.write("\n")
