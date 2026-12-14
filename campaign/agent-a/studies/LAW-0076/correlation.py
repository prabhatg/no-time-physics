"""Fresh unequal-time Gaussian correlation and response check."""
import argparse
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from covariance import (columns,decode,identity,normalized_generator,norm_bound,
                        reference_ground,root_certificate)
from numerics import dump
from predict import apply,schedule

SEED=761208
PIN=F(1,64)
STEP=F(1,32)
LAGS=(16,32)


def local_map(masses,springs):
    a,d,r=normalized_generator(masses,springs)
    m,k=list(map(F,masses)),list(map(F,springs))
    gates=list(schedule(len(m),STEP))
    axes=[]
    for j in range(len(d)):
        e=[F(0)]*len(d)
        e[j]=1/d[j]
        out=apply(e,m,k,gates,lambda v:v)
        axes.append([s*x for s,x in zip(d,out,strict=True)])
    s=np.array(axes,dtype=object).T
    if not np.array_equal(s.T@s,identity(len(s))):
        raise ValueError("Microstep ceased to be orthogonal")
    return a,s,r


def reference_propagation(a,t):
    terms=72
    n=len(a)
    sparse=[[(j,x) for j,x in enumerate(row) if x] for row in a]
    term,total=identity(n),identity(n)
    for i in range(1,terms+1):
        term=np.array([[sum(x*term[j,k] for j,x in row)*t/i for k in range(n)]
                       for row in sparse],dtype=object)
        total=total+term
    d=t*norm_bound(a)
    tail=d**(terms+1)/math.factorial(terms+1)/(1-d/(terms+2))
    return total,tail


def reference(case):
    a,_,_=normalized_generator(case["masses"],case["springs"])
    g=reference_ground(case["masses"],case["springs"])
    c,rc=decode(g["matrix"]),F(g["radius"])
    out={}
    for lag in LAGS:
        t,r=reference_propagation(a,lag*STEP)
        out[str(lag)]={
            "sym":columns(t@c),"comm":columns(t@a),
            "sym_radius":str(norm_bound(t)*rc+r*(norm_bound(c)+rc)),
            "comm_radius":str(r*norm_bound(a)),
        }
    return out


def issue(public,vault):
    rng=random.Random(SEED)
    cases={}
    for n in range(6,10):
        label=f"{rng.getrandbits(48):012x}"
        cases[label]={"masses":[rng.randint(2,4)**2 for _ in range(n)],
                      "springs":[rng.randint(1,3)**2 for _ in range(n-1)]}
    dump(public,cases)
    dump(vault,{label:reference(case) for label,case in cases.items()})
    vault.chmod(0o600)


def forecast(case):
    a,s,_=local_map(case["masses"],case["springs"])
    b=(s-s.T)/(2*STEP)
    q=b.T@b+PIN**2*identity(len(a))
    root,rt,inverse,ri=root_certificate(q,PIN,inverse=True)
    error=(rt+norm_bound(a)**2*ri)/4
    # Sixteen and thirty-two are powers of two.
    t=s.copy()
    out={}
    for power in (2,4,8,*LAGS):
        t=t@t
        if power in LAGS:
            out[str(power)]={"sym":columns((t@root+a@t@inverse@a.T)/4),
                             "comm":columns((t@a+a@t)/2),"sym_radius":str(error)}
    return out


def score(public,predictions,vault):
    cases={}
    for key,case in public.items():
        a,_,r=normalized_generator(case["masses"],case["springs"])
        r=np.asarray(r,dtype=object)
        p=identity(len(a))-np.outer(r,r)/sum(v*v for v in r)
        rows={}
        for lag in LAGS:
            predicted,actual=predictions[key][str(lag)],vault[key][str(lag)]
            sym=norm_bound(p@(decode(predicted["sym"])-decode(actual["sym"]))@p)+F(
                predicted["sym_radius"])+F(actual["sym_radius"])
            comm=norm_bound(decode(predicted["comm"])-decode(actual["comm"]))+F(actual["comm_radius"])
            rows[str(lag)]={"sym_upper":str(sym),"comm_upper":str(comm),
                            "pass":sym<=F(1,500) and comm<=F(1,125)}
        cases[key]=rows
    pairs=[row for case in cases.values() for row in case.values()]
    return {"cases":cases,"summary":{"heldout_lags":len(pairs),"passes":sum(x["pass"] for x in pairs),
                                     "max_sym_upper":str(max(F(x["sym_upper"]) for x in pairs)),
                                     "max_comm_upper":str(max(F(x["comm_upper"]) for x in pairs))}}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("issue","predict","score"))
    p.add_argument("public",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--vault",type=Path)
    p.add_argument("--predictions",type=Path)
    a=p.parse_args()
    if a.mode=="issue":
        issue(a.public,a.output)
    else:
        cases=json.loads(a.public.read_text())
        if a.mode=="predict":
            dump(a.output,{key:forecast(case) for key,case in cases.items()})
        else:
            result=score(cases,json.loads(a.predictions.read_text()),json.loads(a.vault.read_text()))
            dump(a.output,result)
            print(json.dumps(result["summary"],indent=2,sort_keys=True))
