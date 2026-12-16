from geometry import geometry
from shared import get
from flint import arb as A, ctx
from fractions import Fraction as F
from math import prod
import numpy as np
ctx.prec=173

def gate(x,y,d):
    return -1 if not x*y else int(y*9**d*2**(d//2)<=x*10**d<=y*11**d*2**(d//2))
def tick(v):
    return int((v*10**7).floor().unique_fmpz())

def temp(k):
    N=10**7
    J=199*N//400
    assert 0<k<100000
    return (A(prod(range(N-J+1,N-J+k+1)))/A(prod(range(J-k+1,J+1)))).log()

def thermal(i,j):
    if not i*j:return [-1]*5
    rs=[]
    for m in [100,150,199]:
        k=(2*m*j+i)//(2*i)
        if k==0:return [-1]*5
        assert abs(F(m*j,i)-k)<=F(1,2)
        rs.append(A(1) if k==m else temp(k)/temp(m))
    err=max(abs(r/2-1) for r in rs)
    agree=max(rs)/min(rs)-1
    assert err>A('.10') or err<A('.10')
    assert agree>A('.01') or agree<A('.01')
    return [*map(tick,rs),int(err<A('.10')),int(agree<A('.01'))]

def panel():
    for d in [2,4]:
        for n in [128,256,512,1024]:
            P,R=get(d,n,0)
            role=np.random.default_rng([202,d,n]).permutation(n)%4
            assert all(sum(role==i)==n//4 for i in range(4))
            groups=[{i for i in g if role[i]==j} for j,g in zip([0,1,1,2],geometry(d,n))]
            # strict near/far Rindler masks of LAW-0201
            D=10**7
            zones=[set(),set()]
            for i,v in enumerate(np.rint(P*D).astype(np.int64)):
                if role[i]!=3:continue
                t,x,*z=map(int,v)
                t-=D
                x+=3*D//4
                if 4*abs(t)>=x or any(abs(a)>=D//4 for a in z):continue
                q=(8*x)**2-(8*t)**2
                for j,(l,r) in enumerate([(2,6),(6,10)]):
                    if (l*D)**2<q<(r*D)**2:zones[j].add(i)
            S,B,C,E=groups
            for m in [B,C]:
                G=[S,m,E,*zones]
                assert sum(map(len,G))==len(set().union(*G))
            yield d,n,*map(len,groups+zones)

if __name__=='__main__':
 print('d n station moving reverse echo near far temp100 temp150 temp199 lapse agree fwdT fwdL pair all revT revL pair all')
 scores=[]
 for d,n,S,B,C,E,i,j in panel():
    th=thermal(i,j)
    z=[]
    for m in [B,C]:
        t,l=gate(S,m,d),gate(m,E,d)
        z.extend([t,l,min(t,l),min(t,l,*th[3:])])
    print(d,n,S,B,C,E,i,j,*th,*z)
    scores.append(th[3:]+z)
 for status in [1,0,-1]:
    print(status,*[row.count(status) for row in zip(*scores)])
 print('forced',*thermal(1,2))
