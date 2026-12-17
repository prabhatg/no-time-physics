import sys,ctypes as c
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.special import expit,logit
from pair import projection
from math import prod
rng=np.random.Generator(np.random.PCG64(223110))
rel=c.CDLL(sys.argv[1]).relation
rel.argtypes=[c.c_int]+[c.c_void_p]*3
rel.restype=None
a,b=map(float,projection())
grid=np.linspace(0,1,32769)
def generate(sign):
    P=lambda u:0*u if sign==0 else .7+.5*sign*(u*u+a*u+b)
    D=lambda u:1+u*(1-u)*P(u)
    g=grid**2+2*grid**2*(1-grid)*D(grid)
    assert np.diff(g).min()>0
    s=cumulative_simpson(-P(grid)/D(grid),x=grid,initial=0)
    def sample(n,check):
        U=np.sort(rng.random(n))
        u=np.interp(U,g,grid)
        for _ in range(2):
            slope=2*u+2*u*(2-3*u)*D(u)+2*u*u*(1-u)*((1-2*u)*P(u)+u*(1-u)*.5*sign*(2*u+a))
            u-=(u*u+2*u*u*(1-u)*D(u)-U)/slope
        assert np.all((0<u)&(u<1))
        x=expit(logit(u)+np.interp(u,grid,s))
        z=1-np.sqrt(rng.random(n))
        w=rng.random(n)
        t=z+(1-x)*(1-z)*w
        r=np.sqrt(x*(1-x)*(1-z)*w)
        phi=2*np.pi*rng.random(n)
        data=np.column_stack([x,t,r*np.sin(phi),r*np.cos(phi)])
        assert data.flags.c_contiguous
        k=np.zeros(n,np.int32);l=np.zeros_like(k)
        rel(n,data.ctypes.data,k.ctypes.data,l.ctypes.data)
        assert sum(map(int,k))==sum(map(int,l))
        if check:
            # Euclidean 3-ball plus physical conformal time, independent relation.
            y=np.column_stack(((x-t)/2,data[:,2:]))
            h=(x+t)/2
            comp=h[:,None]-h>np.linalg.norm(y[:,None]-y,axis=-1)
            assert np.array_equal(comp.sum(axis=1),k)
        return k,l
    return sample
nodes,wts=np.polynomial.legendre.leggauss(64)
def amp(p):
    p=np.clip(p,-.9,1.4)
    I=-p/2*np.dot(wts,1/(1+(1-nodes**2)*p/4))
    return np.exp(I/2)*(1-2*p/3)**.25
def read(k,l):
    n=len(k)
    def m(j):return np.mean(prod((k.astype(float)-i)/(n-1-i) for i in range(j)))
    C=2*m(1)
    P=(.1-C)*315/4
    return np.array([C,np.mean(k==0),np.mean(l==0),m(2),m(5),amp(P),float(P<-.9 or P>1.4)])
def stat(v):
    return f'{np.mean(v):.9g}±{np.std(v,ddof=1)/np.sqrt(len(v)):.4g}'
with open(sys.argv[2],'w') as fp:
    print('profile,n,trial,c,links,future_links,m2,m5,constantP_A,clipped',file=fp)
    print('n, c, lower and upper links, predecessor fraction factorial m2 m5, A estimate, clip, pooled amplitude, relative error, pass 1%,10%')
    for sign,true in [(0,1),(1,.59800778965619095),(-1,.64924526018764476)]:
        sample=generate(sign)
        for n in [64,256,1024]:
            rows=[]
            for i in range(128):
                v=read(*sample(n,i==0))
                print(sign,n,i,*(f'{z:.12g}' for z in v),file=fp,sep=',')
                rows.append(v)
            rows=np.array(rows).T
            A=amp((.1-np.mean(rows[0]))*315/4)
            err=A/true-1
            print(sign,n,*(stat(v) for v in rows),f'{A:.8g}',f'{err:.8g}',abs(err)<.01,abs(err)<.1)
