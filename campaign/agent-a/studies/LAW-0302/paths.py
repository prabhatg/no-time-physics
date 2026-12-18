"""Generate link path counts and independent thinned clock and ruler records."""
import numpy as np
from scipy.sparse import csr_matrix
import sys,ctypes as ct
from math import pi,log,sqrt
lib=ct.CDLL(sys.argv[1])
f=lib.links
f.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
f.restype=None
D=sqrt(6)/4
c=sqrt(6)/(2*pi)
U=.3440434108371
def sprinkle(r,n):
    a=r.random(n)**.25
    t=(1-a)*r.choice([-1.,1.],n)
    v=r.standard_normal((n,3))
    v*=((a*r.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
    return np.column_stack([t,v])[np.argsort(t)].copy(order='C')
def order(x):
    n=len(x)
    b=np.zeros((n,n),dtype=np.uint8)
    f(n,x.ctypes.data,b.ctypes.data)
    if n<200:
        dt=x[:,None,0]-x[None,:,0]
        m=(dt>0)&(dt**2>np.sum((x[:,None,1:]-x[None,:,1:])**2,axis=2))
        a=m.astype(np.int32)
        assert np.array_equal(b==1,m&(a@a==0))
        assert np.array_equal(b==2,m&(a@a==1))
    return b
def measure(x):
    m=order(x)
    return chain((m==1).astype(float),x),chain(3*(m==1)-4*(m==2),x)
def chain(b,x):
    B=csr_matrix(b,dtype=np.int64)
    v=np.ones(len(x),dtype=np.int64)
    y=[]
    while np.any(v):
        assert int(abs(v).max())*len(v)*4<2**63
        y.append(int(v.sum()))
        v=B@v
    if len(x)<200:
        r=1.375
        L=b/(2*pi*sqrt(6)*r*r)
        T=L.copy()
        G=D*np.eye(len(x))+T
        a=[D]
        for k in range(1,len(y)):
            a.append(int(k==1)+c*U**k*(-1)**(k+1)/k)
            G+=c*U**k*(-1)**(k+1)/k*T
            T=T@L
        z=[1/D]
        for j in range(1,len(a)):
            z.append(-sum(a[i]*z[j-i] for i in range(1,j+1))/D)
        val=sum(q*p/(2*pi*sqrt(6)*r*r)**j for j,(q,p) in enumerate(zip(z,y)))
        assert np.max(abs(T))<1.e-13 and abs(val-np.linalg.inv(G).sum())<1.e-8
    return y
for M in (128,512,2048):
    rng=np.random.default_rng(302000+M)
    mask=np.random.default_rng(302100+M)
    with open('paths%d.txt'%M,'w') as out,open('signed%d.txt'%M,'w') as extra:
        for i in range(256):
            n=rng.poisson(M)
            x=sprinkle(rng,n)
            # central half-duration subdiamond and two spacelike separated
            # quarter-duration probe diamonds at the central slice
            radius=np.linalg.norm(x[:,1:],axis=1)
            ticks=abs(x[:,0])+radius<.5
            side=[abs(x[:,0])+np.linalg.norm(x[:,1:]-[s,0,0],axis=1)<.25 for s in (-.5,.5)]
            keep=mask.random(n)<.5
            y,z=measure(x)
            print(*z,file=extra)
            print(*(int((m & k).sum()) for k in [True,keep] for m in [ticks,*side]),int(keep.sum()),*y,file=out)
    print(M,'passed',flush=True)
