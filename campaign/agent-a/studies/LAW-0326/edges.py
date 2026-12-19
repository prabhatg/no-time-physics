"""Common pairs. Adapted from LAW-0325 detectors.py."""
import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import k0
from math import pi
def state(D,w):
    C=w[:,None]*D*w
    e,Q=np.linalg.eigh(C.T@C)
    return ((Q*np.sqrt(e.clip(0)))@Q.T)/(2*w[:,None]*w)
def one(n,u,v,m):
    C=np.triu(v[:,None]<v,1).astype(float)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,C*.5)
    D=K-K.T
    def tap(x):return .05+.95*np.sin(.5*pi*np.minimum(1,np.minimum(x,1-x)/.15))**2
    i,j=np.where(np.triu(v[:,None]>v,1))
    d=u[j]-u[i];b=v[i]-v[j]
    y=m*np.sqrt(2*d*b)
    good=(abs((u[i]+u[j])/2-.5)<.08)&(abs((v[i]+v[j])/2-.5)<.08)&(abs(np.log(d/b))<.5)&(y<2)
    idx=(10*y[good]).astype(int)
    def sums(a):return np.bincount(idx,weights=a,minlength=20)
    return np.array([sums(np.ones(len(idx))),sums(k0(y[good])/(2*pi))]+
          [sums(state(D,w)[i[good],j[good]]) for w in (np.ones(n),np.sqrt(tap(u)*tap(v)))])
def score(B):
    def moment(a,b):
        r=a.sum(0);s=b.sum(0)
        w=12*pi**2*.1*((np.arange(20)+.5)/10)**3
        z=(w*r[1:]*s[1:]/(r[0]*s[0]).clip(1)).sum(1)
        return np.r_[z,z[2]-z[1]]
    p=moment(B[:8],B[8:])
    v=sum(7*np.var([moment(np.delete(a,i,0),b) for i in range(8)],axis=0) for a,b in [(B[:8],B[8:]),(B[8:],B[:8])])
    print('ref SJ smooth delta then SE',*p,*np.sqrt(v))
def bd():
    rng=np.random.default_rng(32692)
    eps=np.array([.01,.02,.05])
    for k in [0,1]:
        res=[]
        for _ in range(128):
            u,v=rng.uniform(-.6,0,(2,rng.poisson(4000*.36/(1-.36*k)**2)))
            take=rng.random(len(u))<((1-.36*k)/(1-k*u*v))**2
            v=v[take][np.argsort(-u[take])]
            # Interval cardinality between point and tip at the origin
            count=np.array([(v[:i]>x).sum() for i,x in enumerate(v)])[:,None]
            z=eps/(1-eps)
            weights=(1-eps)**count*(1-2*count*z+count*(count-1)*z*z/2)
            res.append(-8*4000*eps*(-.5+eps*weights.sum(0)))
        print('BD true',4*k,'mean SE',*np.mean(res,0),*np.std(res,0,ddof=1)/np.sqrt(128))
        np.savetxt('bd%d.dat'%k,res,fmt='%.12g')
if __name__=='__main__':
    bd()
    rng=np.random.default_rng(32693)
    hosts=[(np.sort(rng.random(800)),rng.random(800)) for i in range(16)]
    for m in (2,4):
        x=np.array([one(800,u,v,m) for u,v in hosts])
        np.savetxt('edge%d.dat'%m,x.reshape(-1,20),fmt='%.12g')
        print('m',m);score(x)
