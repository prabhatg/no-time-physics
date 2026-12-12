"""Exact Gaussian-rational relational forecast using unit-port records only."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from pathlib import Path
import sys,json
from lattice import lattice

def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def line(u):return (1-u*u)/(1+u*u),2*u/(1+u*u)
def load(rec):
    x,y=F(*rec[:2]),F(*rec[2:])
    assert x*x+y*y==1
    return y/(1+x)
def sq(z):return z[0]*z[0]+z[1]*z[1]
def phase(records,n):
    z=(F(1),F(0))
    for rec in records:z=mul(z,line(n*load(rec)))
    return z
def as_c(z):return complex(*z)

def predict(records,split):
    t,r=F(split[0],split[2]),F(split[1],split[2])
    assert t*t+r*r==1
    factor=[F(3,5),F(4,5)*t,F(4,5)*r]
    a,b=phase(records,1),phase(records,2)
    assert sq(a)==sq(b)==1
    dark=sq(tuple(x-y for x,y in zip(mul(a,a),b)))/4
    bat=[F(0)]*5
    means=[F(0)]*12
    vec=[]
    ledger=[]
    for labels in product(range(3),repeat=3):
        z=(F(1),F(0))
        fired=success=0
        for code,n,turn in zip(labels,[1,1,2],[a,a,b]):
            if code:
                z=mul(z,turn)
                fired+=n
            if code==1:success+=n
            z=mul(z,(factor[code],0))
        refl=fired-success
        entry=[0,8*success,4*refl,fired,4*refl,success,refl,0,-fired,2*refl,success,-refl]
        assert sum(entry[:7])==10*fired and sum(entry[7:])==0
        bat[4-fired]+=sq(z)
        means=[m+sq(z)*v for m,v in zip(means,entry)]
        ledger.append(entry)
        vec.append(as_c(z))
    assert sum(bat)==1
    C=2*factor[0]*factor[1]
    return dict(vec=vec,clocks=[float(C)*as_c(z) for z in (a,a,b)],
                bat=list(map(float,bat)),means=list(map(float,means)),
                ledger=ledger,dark=float(dark),miss=[float(factor[2]**2)]*3)

def bridge(x,y,h):
    _,S,*_=lattice(x,y,h,64)
    f,V=np.linalg.eigh(32j*(S-S.T))
    ix=np.flatnonzero(f*abs(V[0])**2>1e-9)[[0,-1]]
    lo,hi=f[ix]
    return [lo,hi,lo*np.arcsin(hi/64)/np.arcsin(lo/64)-hi]

if __name__=='__main__':
    root=Path(sys.argv[1])
    packet=json.loads((root/'records.json').read_text())
    rows=[predict(*p) for p in packet]
    np.savez_compressed(root/'predictions.npz',
        **{k:np.array([r[k] for r in rows]) for k in rows[0]},
        field=[bridge(x,y,h) for x,y in [(3,4),(5,3)] for h in (0,2)])
