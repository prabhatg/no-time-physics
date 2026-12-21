"""Geometry-only reader for nested powers and an unannounced density drift."""
import numpy as np
from scipy.special import beta
from scipy.optimize import brentq
from math import prod,exp
def prob(d):return prod((d-j)/(2*d-j) for j in range(4))
def fit(pairs,rel):
    lo=np.full(len(rel),3.)
    hi=np.full(len(rel),100.)
    assert min(rel)>0 and np.max(rel/(2*pairs))<prob(100)
    for _ in range(48):
        d=(lo+hi)/2
        low=prob(d)<rel/(2*pairs)
        lo,hi=np.where(low,d,lo),np.where(low,hi,d)
    return (lo+hi)/2
def lens(t,d,D):return (t-d/2)**(D-1)*(t-d/2+D*d/4)
def invert(age,c,D):
    lo=np.zeros_like(age);hi=2*age
    for _ in range(48):
        x=(lo+hi)/2
        high=lens(age,x,D)<c
        lo,hi=np.where(high,lo,x),np.where(high,x,hi)
    return x
def summarize(e,valid):
    a=e[valid]
    return 'valid %d hits %d q10/50/90 %.6f %.6f %.6f medabs %.7f'%(len(a),sum(abs(a)<.03),*np.quantile(a,[.1,.5,.9]),np.median(np.where(valid,abs(e),np.inf)))
n=100000
for host,ds in [(2,[12]),(23,[12,16])]:
    ds=np.array(ds)
    w=3.**(ds-4)*beta(ds-3,4)
    w/=sum(w)
    def F(t):return (np.array(t)[...,None]**ds)@w
    pc=sum(a*b*beta(i+j-3,4)/beta(i-3,4) for i,a in zip(ds,w) for j,b in zip(ds,w))
    D=brentq(lambda u:prob(u)-pc,3,100)
    tags=F([1/3,4/9,5/9,2/3,.72,1])
    ages=tags**(1/D)
    print(host,'p %.9f D %.6f limit gap signed %.7f'%(pc,D,3*(ages[1]-ages[0])/(ages[3]-ages[0])-1))
    med=[]
    for e in [26,28,30,32]:
        g=np.random.default_rng([390,host,e])
        N=2**e
        pairs=g.poisson(N/2,n)//2
        d=fit(pairs,g.binomial(pairs,2*pc))
        v=g.poisson(np.diff(np.r_[0,tags])*N/2,(n,6)).cumsum(axis=1)
        h=(v[:,:5]/v[:,5,None])**(1/d[:,None])
        valid=(np.diff(h,axis=1).min(axis=1)>0)&(h[:,0]>=.12)&(h[:,4]<=.85)
        err=3*(h[:,1]-h[:,0])/np.maximum(h[:,3]-h[:,0],1e-12)-1
        print(host,e,'gap',summarize(err,valid))
        med.append(np.median(np.where(valid,abs(err),np.inf)))
    print(host,'log2 slope %.5f'%np.polyfit([26,28,30,32],np.log2(med),1)[0])
