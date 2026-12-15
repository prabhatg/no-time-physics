"""Common scalar observables on all T24 fields in saved order."""
import numpy as np,sys
from pathlib import Path
from itertools import combinations
root=Path(sys.argv[1])
x=.10652
def b(y):return np.cosh(8*np.arcsinh(np.sqrt(y)/2))
def take(A):
    p=A[...,0]
    u=A[...,1:].transpose(3,0,1,2)
    def step(a,i):return np.roll(a,-1,2-i)
    f=[u[i]+step(u[j],i)-step(u[i],j)-u[j] for i,j in combinations(range(3),2)]
    v=np.cos(np.stack([*u,*[p-step(p,i)-u[i] for i in range(3)],*f]))
    r=x*x+2
    d=2*r*(r*r-2)/(b(x*x)-v)
    y=np.log((b(x*x+.0001)-v)/(b(x*x)-v))
    # Equal-slice closed planar paths and an anticorrelated phase recovery.
    out=[d.mean(),np.exp(-y[...,:3].sum()),np.exp(-y.sum())]
    for q in [1,2]:
        for l in [1,2,3]:
            g=sum(np.roll(f[0],(i,j),(1,2)) for i in range(l) for j in range(l))
            w=np.exp(1j*q*g)
            out.extend([w.real.mean(),w.imag.mean(),(w*np.conj(w)).real.mean()])
    return out
if len(sys.argv)>2:
    for h in [0,1]:
        for a in np.fromfile(root/f'{h}.bin').reshape(128,24,6,6,4):
            print(*('%.12g'%v for v in take(a)))
else:
    x=np.loadtxt(root/'joint')
    y=np.loadtxt(root/'rows')
    w=np.exp(y[:,2]-max(y[:,2]));w/=sum(w)
    def score(z):
        q=z[3:].reshape(-1,3)
        vis=np.hypot(*q[:,:2].T)
        assert max(abs(q[:,2]-1))<1e-10
        return np.r_[z[0],-np.log(z[1]),-np.log(z[2]),np.log(z[2])/2-np.log(z[1]),vis,.92*vis]
    def jack(n):
        a=(x*w[:,None]).reshape(-1,n,x.shape[1]).sum(1)
        return np.std([score((w@x-u)/(1-s)) for u,s in zip(a,w.reshape(-1,n).sum(1))],0)*np.sqrt(len(a)-1)
    print('D half full excess V(q=1,2 l=1..3) incident modulation')
    for r in [score(w@x),jack(16),jack(32)]:print(*('%.9g'%v for v in r))
    for v in x[:,1:3].T:
        a=w*v
        print('importance ESS %.6g'%(sum(a)**2/(a@a)))
