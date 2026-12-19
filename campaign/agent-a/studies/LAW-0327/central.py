"""SJ split-host moment with region and domain varied separately."""
import numpy as np
from scipy.special import k0
from scipy.linalg import solve_triangular
from math import pi
def trial(n,m,rng):
    u=np.sort(rng.random(n));v=rng.random(n)
    C=np.triu(v[:,None]<v,1).astype(float)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,.5*C)
    D=K-K.T
    e,Q=np.linalg.eigh(D.T@D)
    W=(Q*np.sqrt(e.clip(0)))@Q.T/2
    i,j=np.where(np.triu(v[:,None]>v,1))
    d=u[j]-u[i];b=v[i]-v[j]
    y=m*np.sqrt(2*d*b)
    basic=(abs(np.log(d/b))<.5)&(y<2)
    i=i[basic];j=j[basic];y=y[basic]
    c0=np.maximum(abs((u[i]+u[j])/2-.5),abs((v[i]+v[j])/2-.5))
    dist=np.maximum(abs(u-.5),abs(v-.5))
    out=[]
    for measure in [c0,np.maximum(dist[i],dist[j])]:
        for half in [.04,.08,.16]:
            mask=measure<half
            k=(10*y[mask]).astype(int)
            def sums(A):return np.bincount(k,weights=A,minlength=20)
            out.append([sums(np.ones(len(k))),sums(k0(y[mask])/(2*pi)),sums(W[i[mask],j[mask]])])
    return out
def score(B):
    def moments(a,b):
        r=a.sum(0);s=b.sum(0)
        w=12*pi**2*.1*((np.arange(20)+.5)/10)**3
        return (w*r[1:]*s[1:]/(r[0]*s[0]).clip(1)).sum(1)
    c=len(B)//2;a=B[:c];b=B[c:]
    count=np.count_nonzero(a[:,0].sum(0)*b[:,0].sum(0))
    v=sum((c-1)*np.var([moments(np.delete(x,i,0),y) for i in range(c)],axis=0) for x,y in [(a,b),(b,a)])
    print(count,*moments(a,b),*np.sqrt(v))
rng=np.random.default_rng(32722)
for n,m,reps in [(1600,4,12),(1600,6,12),(1600,8,12),(2400,8,8)]:
    a=np.array([trial(n,m,rng) for _ in range(reps)])
    np.savetxt('central%d_%d.dat'%(n,m),a.reshape(-1,20),fmt='%.12g')
    print(n,m,reps,'bins ref SJ ref_SE SJ_SE')
    for b in a.transpose(1,0,2,3):score(b)
