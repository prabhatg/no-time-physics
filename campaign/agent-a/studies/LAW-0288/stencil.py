"""Frozen compact move generator from LAW-0287/stress.py."""
from collections import Counter
from itertools import product
from flint import arb,ctx
ctx.prec=160
def stencil(i,j,shear,copy=0):
    k=3-i-j
    def x(a,b,c):
        v=[0]*3
        v[i],v[j],v[k]=a,b,c
        return tuple(v)
    w={}
    def edge(u,v,m,channel=0):
        key=(*sorted((u,v)),channel)
        assert key not in w
        w[key]=m
    if not shear:
        for a in [0,1]:
            edge(x(0,a,0),x(1,a,0),1,copy)
            edge(x(a,0,0),x(a,1,0),1,copy)
            edge(x(0,a,0),x(1,1-a,0),-1)
    else:
        for z in [-1,0,1]:
            for a,b in product(range(2),repeat=2):
                m=(2*a-1)*(2*b-1)
                p=x(a,b,z)
                if not a:
                    edge(p,x(1-a,1-b,z),m*(1 if z else -2))
                if z:
                    edge(p,x(1-a,b,0),-m)
                    edge(p,x(a,1-b,0),-m)
                    for t in [0,1]:edge(p,x(a,b,0),m,t)
    return w
