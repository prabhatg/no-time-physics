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
    for t in [.5,.6]:
        y=lens(t,.8,ds)@w
        x=brentq(lambda s:lens(F(t)**(1/D),s,D)-y,0,2*F(t)**(1/D))
        print(host,t,'limit ruler %.7f rel %.7f'%(x,x/.8-1))
    med=[]
    for e in [26,28,30,32]:
        g=np.random.default_rng([389,host,e])
        N=2**e
        pairs=g.poisson(N/2,n)//2
        d=fit(pairs,g.binomial(pairs,2*pc))
        v=g.poisson(np.diff(np.r_[0,tags])*N/2,(n,6)).cumsum(axis=1)
        h=(v[:,:5]/v[:,5,None])**(1/d[:,None])
        valid=(np.diff(h,axis=1).min(axis=1)>0)&(h[:,0]>=.12)&(h[:,4]<=.85)
        err=3*(h[:,1]-h[:,0])/np.maximum(h[:,3]-h[:,0],1e-12)-1
        print(host,e,'gap',summarize(err,valid))
        med.append(np.median(np.where(valid,abs(err),np.inf)))
        for t in [.5,.6]:
            # Independent lens shot, same host and exposure, fresh exponent calibration
            g=np.random.default_rng([389,host,e,int(10*t)])
            pairs=g.poisson(N/2,n)//2
            d=fit(pairs,g.binomial(pairs,2*pc))
            f=F(t);y=lens(t,.8,ds)@w
            c,a,b,r=g.poisson(np.array([y,f-y,f-y,1-2*f+y])*N/2,(n,4)).T
            total=c+a+b+r
            age=((c+(a+b)/2)/total)**(1/d)
            x=invert(age,c/total,d)
            print(host,e,t,'mean %.6g blank %.8g'%(N*y/2,exp(-N*y/2)),summarize(x/.8-1,c>0))
    print(host,'log2 slope %.5f'%np.polyfit([26,28,30,32],np.log2(med),1)[0])
# Exploratory model-aware reader. A triple yields two nested indicators.
from numpy.polynomial import Polynomial as P
from itertools import product
ds=[12,16]
w=[P([0,1]),P([1,-1])]
def moment(k):
    return sum(prod(w[i] for i in idx)*beta(sum(ds[i] for i in idx)-3,4)/beta(ds[idx[0]]-3,4)
        for idx in product(range(2),repeat=k+1))
p,q=moment(1),moment(2)
true=1/(1+81*beta(13,4)/beta(9,4))
other=(p-p(true)).roots()[1]
print('weights %.8f %.8f pair %.9f fork %.9f %.9f'%(true,other,p(true),q(true),q(other)))
def past(x,t):return x*t**12+(1-x)*t**16
def lensmix(x,t,d):return x*lens(t,d,12)+(1-x)*lens(t,d,16)
def inverse(f,y,top):
    lo=np.zeros(n);hi=top
    for _ in range(44):
        a=(lo+hi)/2
        high=f(a)>y
        lo,hi=np.where(high,lo,a),np.where(high,a,hi)
    return a
for e in [26,28,30,32]:
    g=np.random.default_rng([389,123,e])
    N=2**e
    groups=g.poisson(N/2,n)//3
    pairs=g.binomial(groups,p(true))
    forks=g.binomial(pairs,q(true)/p(true))
    disc=p.coef[1]**2-4*p.coef[2]*(p.coef[0]-pairs/groups)
    x,y=[np.clip((-p.coef[1]+sign*np.sqrt(np.maximum(disc,0)))/(2*p.coef[2]),0,1) for sign in [1,-1]]
    r=np.where(abs(q(x)-forks/groups)<=abs(q(y)-forks/groups),x,y)
    f=past(true,.6);J=lensmix(true,.6,.8)
    c,a,b,h=g.poisson(np.array([J,f-J,f-J,1-2*f+J])*N/2,(n,4)).T
    tot=c+a+b+h
    age=inverse(lambda t:past(r,t),(c+(a+b)/2)/tot,1.)
    val=inverse(lambda d:-lensmix(r,age,d),-c/tot,2*age)
    print('fork',e,'wrong branch',sum(r>.37),summarize(val/.8-1,c>0))
