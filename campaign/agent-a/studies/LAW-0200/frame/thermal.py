"""Thermal energy exchange line by reflected positive vectors, no diagonalization trusted."""
from flint import arb as A,ctx
import numpy as np
ctx.prec=1200
def tick(x):
    return int((x*10**9).floor().unique_fmpz())
for l in (64,128,256,512):
    a=A.pi()/8
    m=l//4
    N=[1+(4*i*A.pi()/l).cos()/8 for i in range(m+1)]
    J=[(u+v)/(2*a*a) for u,v in zip(N,N[1:])]
    V=[u*(u+b+c) for u,b,c in zip(N,[J[0]]+J,J+[J[-1]])]
    H=[(u*v).sqrt()*j for u,v,j in zip(N,N[1:],J)]
    h=np.array(list(map(float,H)))
    h[0]*=np.sqrt(2)
    h[-1]*=np.sqrt(2)
    D=np.diag(list(map(float,V)))-np.diag(h,1)-np.diag(h,-1)
    q=round(np.linalg.eigvalsh(D)[0]*10**12)
    def shoot(k):
        v,w=A(1),(V[0]-k)/(2*H[0])
        for i in range(1,m):
            assert w>0
            v,w=w,((V[i]-k)*w-H[i-1]*v)/H[i]
        assert w>0
        diff=(V[m]-k)*w-2*H[-1]*v
        return w,diff
    lo,hi=q-1,q+1
    scale=10**12
    assert shoot(A(lo)/scale)[1]>0 and shoot(A(hi)/scale)[1]<0
    for i in range(180):
        scale*=2
        mid=lo+hi
        lo*=2;hi*=2
        r=shoot(A(mid)/scale)[1]
        if r>0:lo=mid
        else:
            assert r<0
            hi=mid
    u=A(lo+1,1)/scale
    w,_=shoot(u)
    omega=2*u.sqrt()
    ratio=(-2*omega).exp()
    intensity=(N[0]/N[-1])**2/(w*w*w*w)
    assert ratio>0 and intensity>0
    print(l,q,tick(ratio),tick(omega/N[0]),tick(omega/N[-1]),tick(intensity.log()/A(10).log()))
