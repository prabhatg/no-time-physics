"""Coarse, observable conditional transition model. No bath microstate labels."""
from functools import lru_cache
import itertools
import numpy as np
from io45 import decode

def pairs(s):return sum(a*b for a,b in zip(s,s[1:]))
def triples(s):return sum(a*b*c for a,b,c in zip(s,s[1:],s[2:]))
def setup(case):
    s=decode(case['initial']);return (s,case['bath_cells'],case['initial_bath']-pairs(s))

def options(s,K,E,q,clamped=None):
    n=len(s); stay=0.;blocked=0.
    for i in range(n-1):
        chance=1/(n-1)
        if s[i]==s[i+1]:stay+=chance;continue
        t=list(s);t[i],t[i+1]=t[i+1],t[i];t=tuple(t)
        da=pairs(t)-pairs(s);occ=E+pairs(s) if clamped is None else clamped
        accept=(K-occ)/K if da==1 else (q*occ/K if da==-1 else 1.)
        if clamped is None and ((da==1 and occ==K) or (da==-1 and occ==0)):blocked+=chance
        if accept: yield t,chance*accept,i,s[i]-s[i+1],da,0.
        stay+=chance*(1-accept)
    yield s,stay,-1,0,0,blocked

def macro(case,q,fixed):
    initial,K,E=setup(case);n=len(initial)
    states=[s for s in itertools.product((0,1),repeat=n) if sum(s)==sum(initial) and (fixed or 0<=E+pairs(s)<=K)]
    number={s:i for i,s in enumerate(states)}
    P=np.zeros((len(states),len(states))); block=np.zeros(len(states))
    for s,i in number.items():
        for t,p,j,d,da,b in options(s,K,E,q,case['initial_bath'] if fixed else None):
            P[i,number[t]]+=p;block[i]+=b
    assert max(abs(P.sum(axis=1)-1))<1e-12
    row=np.eye(len(states))[number[initial]];blocked=0.
    for _ in range(case['attempts']):
        blocked+=row@block;row=row@P
    return dict(zip(states,row)),blocked

def equilibrium(case,q):
    import math
    ini,K,E=setup(case);scores={}
    for s in itertools.product((0,1),repeat=len(ini)):
        u=E+pairs(s)
        if sum(s)==sum(ini) and 0<=u<=K:
            scores[s]=math.comb(K,u)*q**(-pairs(s))
    z=sum(scores.values());return {s:x/z for s,x in scores.items()}
