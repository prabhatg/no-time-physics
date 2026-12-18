"""Benincasa-Dowker action in units ell^2/(8 pi G)."""
import numpy as np
from flint import arb as A,ctx
from pathlib import Path
from math import comb
def mean(M,k):
    ctx.prec=int(180+2*M*(8/k)**4)
    eps=(A(8)/k)**4
    y=M*eps
    cur=A(1); tot=A(0)
    for i in range(12000):
        term=cur*3/((i+1)*(i+2)**2*(2*i+3)*(2*i+5))
        tot+=term
        cur*=-y/(i+1)
        if abs(cur)<A('1e-35') and i>float(y):
            tot+=A(0,'1e-34')
            break
    else: raise ValueError()
    ans=4/A(6).sqrt()/eps.sqrt()*(y-y*y*tot)
    assert ans.rad()<A('1e-24')
    ctx.prec=160
    return +ans
grid=list(range(8,33))+[48,64]
passes=[]
for M in [128,512,2048]:
    rows=[np.fromstring(x,sep=' ') for x in Path('raw%d.txt'%M).read_text().splitlines()]
    assert len(rows)==1024
    z=max(map(len,rows))
    data=np.array([np.pad(x,(0,z-len(x))) for x in rows]);n=data[:,0]
    print('M r mean variance sd/mean exact mean / joint zscore margin95_low high')
    y0=float((A(24)*A.pi()*M).sqrt())
    ok=[];good=[];vals=[]
    for k in grid:
        r=k/8;eps=r**-4
        j=np.arange(z-1,dtype=float)
        f=sum(t*eps**i*(1-eps)**np.maximum(j-i,0)*np.array([comb(jj,i) for jj in range(z-1)]) for i,t in enumerate([1,-9,16,-8]))
        a=4/np.sqrt(6)*np.sqrt(eps)*(n-eps*(data[:,1:]@f))
        vals.append(a)
        mu=a.mean();sd=a.std(ddof=1);em=float(mean(M,k))
        # delete-block jackknife of mean minus standard deviation
        x=np.array([np.delete(a,np.s_[i:i+32]) for i in range(0,1024,32)])
        err=np.sqrt(31)*(x.mean(1)-x.std(1,ddof=1)).std()
        print(M,r,*(format(w,'.7g') for w in [mu,sd**2,sd/mu,em,em/y0,(mu-em)*32/sd,mu-sd-1.96*err,mu-sd+1.96*err]))
        if sd<abs(mu):
            ok.append(r)
            if abs(em/y0-1)<.20:good.append(r)
    print('first and joint pass',M,ok[0],good)
    passes.append(good)
both=sorted(set.intersection(*map(set,passes)))
print('all sizes',both)
for ok in [both,passes[-1]]:
    for p in (0,-1):
        if ok:
            w=np.array(ok,dtype=float)**p
            print('conditional prior power',p,'mean',format(np.average(ok,weights=w),'.7g'),'median',ok[np.searchsorted(w.cumsum(),w.sum()/2)])
