import numpy as np
from bisect import bisect_left
# Two rank lists encode the intersection order. Endpoints come first.
def read(P,rho):
    a,b,c,d,e,f=P[:6];p=P[6:]
    seq=p[((a<p)&(p<b)).all(1)]
    tails=[]
    for y in seq[np.argsort(seq[:,0]),1]:
        i=bisect_left(tails,y)
        if i==len(tails):tails.append(y)
        else:tails[i]=y
    R=[len(tails)/2/np.sqrt(rho),np.sqrt(len(seq)/rho)]
    for anchor in [e,f]:
        A=((c<p)&(p<anchor)).all(1);B=((d<p)&(p<anchor)).all(1)
        X,Y,Z=sum(A&~B),sum(B&~A),sum(A&B)
        R.append(np.sqrt(X*Y/rho/(Z+1)))
    return R
tags=np.array([[.15,.2],[.85,.8],[.25,.7],[.75,.3],[1,1],[.751,.701]])
rng=np.random.default_rng(34052)
def metric(t):return np.sqrt(abs(np.prod(t[[1,3]]-t[[0,2]],1)))[[0,0,1,1]]
print('flat and square twin and cubic twin intervals',metric(tags),metric(tags**2),metric(tags**3))
with open('instruments.dat','w') as out:
 for rho in [64,256,1024,4096]:
    rows=[]
    for j in range(512):
        A=np.vstack((tags,rng.random((rng.poisson(rho),2))))
        P=A.argsort(0).argsort(0)
        assert all(np.array_equal(P,(A**q).argsort(0).argsort(0)) for q in [2,3])
        y=read(P,rho);rows.append(y)
        print(rho,j,len(A)-6,*['%.10g'%x for x in y],file=out)
    E=np.array(rows)/metric(tags)-1
    for k,v in enumerate(E.T):
        r=np.sqrt(np.mean(v*v));h=1.96*np.std(v*v,ddof=1)/np.sqrt(len(v))/2/r
        print(rho,['chain','count','ruler','near'][k], 'bias rms half q025 q975 fail05 zero',*['%.7g'%x for x in [v.mean(),r,h,*np.quantile(v,[.025,.975]),sum(abs(v)>.05),sum(v==-1)]])
