"""Neutral cut at zero plaquette coupling. Direct independent check by phase cubature."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from itertools import product
from math import comb,pi
import numpy as np

def inv(a,b):
    return sum((b & ((1<<i)-1)).bit_count() for i in range(a.bit_length()) if a>>i & 1)

def mul(a,b):
    # Interleaved bar and psi, each increasing on its own list.
    if any(i&j for i,j in zip(a,b)):
        return 0,()
    return (-1)**sum(inv(i,j) for i,j in zip(a,b)),tuple(i|j for i,j in zip(a,b))

def adj(a):
    return tuple(v for x,y in zip(a[::2],a[1::2]) for v in (y,x))

def calc(N,m):
    # Single open spatial edge on each slice, t=1/2. T scaled by t^(-2N).
    f=(1<<N)-1
    states=[(a,b) for a,b in product(range(f+1),repeat=2) if a.bit_count()==b.bit_count()]
    cut=[x+y for x,y in product(states,repeat=2)]
    I={a:i for i,a in enumerate(cut)}
    n=len(I)
    assert n==comb(2*N,N)**2
    P={x+adj(x):1 for x in states}
    for site,flav in product(range(2),range(N)):
        c=(1<<flav,)*2
        a=(0,0)+c if site else c+(0,0)
        for b,w in list(P.items()):
            sign,d=mul(a,b)
            if sign:P[d]=P.get(d,0)+2*m*sign*w
    J=np.zeros((n,n))
    R=np.zeros_like(J)
    for a,i in I.items():
        c=tuple(f^x for x in adj(a))
        J[i,I[c]]=mul(adj(a),c)[0]
        for b,w in P.items():
            s,d=mul(a,b)
            if s:R[I[d],i]=s*w
    assert np.allclose(J.T@J,np.eye(n)) and np.array_equal(J,J.T)
    assert np.array_equal(R,np.tril(R)) and np.all(R.diagonal()==1)
    T=J@R
    assert np.array_equal(T.T,T) and np.array_equal(T@T,R.T@R)
    assert T[-1,-1]==0 and T[-1,0]==1
    val,U=np.linalg.eigh(T)
    A=(U*abs(val))@U.T
    assert np.max(abs(A@A-T@T))<1.e-10
    neg=(val<0).sum()
    assert neg==(n-int(J.trace()))//2 and val[0]<0<val[-1] and min(val**2)>1.e-8
    return (val**4).sum(),neg,n,min(val**2),A[-1,-1]

def direct(N,m):
    # A 2 x 4 ladder. Tree phases set to one, remaining five links independently
    # average over N+1 roots of unity. det^N is Laurent degree at most N per link.
    vals=np.exp(2j*pi*np.arange(N+1)/(N+1))
    total=0j
    for angles in product(vals,repeat=5):
        D=m*np.eye(8,dtype=complex)
        for s in range(4):
            p=2*s
            D[p,p+1]=.5
            D[p+1,p]=-.5
            for x in range(2):
                i,j=p+x,(p+2+x)%8
                u=angles[s] if x else 1 if s<3 else angles[-1]
                z=.5*(-1)**x*u
                D[i,j]=z
                D[j,i]=-z.conjugate()
        total+=np.linalg.det(D)**N
    assert abs(total.imag)<1.e-8
    return total.real*2**(8*N)/(N+1)**5

print('open 2 x periodic 4, t=1/2. Normalized one-slice transfer T / t^(2N)')
print('N  m  dim  negative  min-square  abs(T)_full,full  tr(T^4) matched determinant')
for n,m in product((1,2,3),(0,.25)):
    z,r,d,a,b=calc(n,m)
    check=direct(n,m)
    assert abs(check-z)<1.e-10*max(1,z),(n,m,z,check)
    print('%d %.2f %d %d %.7g %.7g %.10g'%(n,m,d,r,a,b,z))
print('6/6 determinant comparisons within 1e-10 relative; squared transfer identical to positive rival.')
