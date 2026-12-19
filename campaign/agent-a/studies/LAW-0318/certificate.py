"""Inertia bounds at rational test energies on the infinite two-arm lattice."""
from flint import fmpq as F
from itertools import product
from spectra import direct
import math
def inertia(N,R,m,s,x,lower):
    # Complement block >= b I after subtracting x. Cross coupling supported on boundary.
    b=F(R*(N+1)**2,2)-F(14,5)-x
    assert b>0
    rows=list(product(range(-N,N+1),repeat=2)); index={e:i for i,e in enumerate(rows)}
    L=[{} for _ in rows]
    for i,(a,c) in enumerate(rows):
        d=F(R*(a*a+c*c),2)+2*m*(a+c-s)**2-x
        if lower and max(abs(a),abs(c))==N:d-=F(14,5)**2/b
        L[i][i]=d
        for u,v,w in [(1,0,F(-1,2)),(0,1,F(-1,2)),(1,-1,F(-2,5))]:
            j=index.get((a+u,c+v))
            if j is not None:L[i][j]=w
    count=0
    for i,row in enumerate(L):
        p=row.pop(i);assert p!=0
        count+=int(p<0)
        for j,a in row.items():
            z=a/p
            for k,c in row.items():
                if k>=j:L[j][k]=L[j].get(k,0)-z*c
    return count

def enclose(R,m,s,k):
    # Eigensolver proposes a rational bracket. Only inertia decides acceptance.
    val=direct(2,8,R,m,s)[0][k]
    for N in (4,5,6):
        for scale in (10**7,10**5):
            t=math.floor(val*scale)
            l,u=F(t-1,scale),F(t+2,scale)
            if inertia(N,R,m,s,l,True)<=k and inertia(N,R,m,s,u,False)>k:
                print('level',R,m,s,k,'N',N,'bracket',l,u)
                return l,u
    raise ValueError((R,m,s,k))
for R,m in [(1,2),(3,1),(5,1),(7,2),(9,2)]:
    a,b=enclose(R,m,0,0);c,d=enclose(R,m,1,0);e,f=enclose(R,m,1,1)
    print('certified R m Ulo Uhi gapLo gapHi',R,m,c-b,d-a,e-d,f-c)
