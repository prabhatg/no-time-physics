"""Unrestricted optimal unitary work, no hidden bath. Group exact multiplicities."""
import numpy as np
from math import sqrt,comb,exp,log,fsum
from scipy.optimize import brentq
from response import cell,predict
b=.25
print('chains Kshared Ksep Kpop',*predict([cell(0,6,1),cell(1,6,.75)],b)[4:7])
r=sqrt(2)
p,q=[1/(1+exp(g)) for g in (1,r)]
v,w=p*(1-p),2*q*(1-q)
loss=4*v*w/(v+w)
K=loss/2
def gaps(x):return (1+x,r*(1-x))
def energy(x,t):
    return sum(g/(1+exp(t*g)) for g in gaps(x))
def entropy(x,t):
    return sum(log(1+exp(-t*g)) for g in gaps(x))+t*energy(x,t)
s=entropy(0,1)
def gibbs(x):return energy(x,brentq(lambda t:entropy(x,t)-s,.1,4,xtol=1e-14))
print('frozen and Gibbs local K',K,K-loss)
def passive(n,x):
    # Each group of descending initial populations is filled into the
    # lowest remaining final energies. Python integers represent degeneracies.
    c=[comb(n,i) for i in range(n+1)]
    a,b=gaps(x)
    groups=[(i+r*j,i*a+j*b,u*z) for i,u in enumerate(c) for j,z in enumerate(c)]
    inp=sorted(groups)
    out=sorted(groups,key=lambda h:h[1])
    Z=((1+exp(-1))*(1+exp(-r)))**n
    i=0
    rem=out[i][2]
    terms=[]
    for e,_,m in inp:
        prob=exp(-e)/Z
        while m:
            d=min(m,rem)
            terms.append((d*prob)*out[i][1])
            m-=d
            rem-=d
            if rem==0:
                i+=1
                if i<len(out):rem=out[i][2]
    assert i==len(out)
    return fsum(terms)/n
for h in (.001,.1):
    G=[gibbs(x) for x in (-h,h)]
    def curvature(u):return K+(sum(u)-2*energy(0,1))/h**2
    print('strain and equilibrium secant',h,curvature(G))
    for j in range(9):
        n=2**j
        y=[passive(n,x) for x in (-h,h)]
        assert min(np.subtract(y,G))>=-1e-9
        k=curvature(y)
        print('pairs K',n,k)
        if h==.001 and n<=2:assert abs(k-K)<1e-7
    print('negative by 256',k<0)
