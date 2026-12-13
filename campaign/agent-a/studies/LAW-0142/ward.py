"""On-shell contact, exterior algebra via its two 3x3 Pluecker minors.
All-outgoing leg numbers 1..6. No fitting to the angular zero.
"""
import sympy as S
from itertools import combinations
from functools import lru_cache
from random import Random
from math import comb
from operator import mul
R=S.Rational
pairs=list(combinations(range(1,7),3))
def check(lam,til,full=False):
    l=S.Matrix(lam).T;t=S.Matrix(til).T
    assert (l*t.T).applyfunc(S.expand)==S.zeros(2)
    assert l.rank()==t.rank()==2
    def bracket(z,i,j):return S.expand(z[0,i-1]*z[1,j-1]-z[1,i-1]*z[0,j-1])
    a=lambda i,j:bracket(l,i,j)
    b=lambda i,j:bracket(t,i,j)
    def matrix(i):
        v=[b(2,i),b(i,1),0,0,0,0];v[i-1]=b(1,2)
        z=l.col_join(S.Matrix([v]))
        assert (z*t.T).applyfunc(S.expand)==S.zeros(3,2)
        return z
    A,B=matrix(5),matrix(6)
    assert A.col_join(B).rank()==4
    # 3-forms solving both Ward systems for one R index.
    def vec(M):return {p:S.expand(M[:,[x-1 for x in p]].det()) for p in pairs}
    u,v=vec(A),vec(B)
    if full:
        # independent exterior multiplication and contraction, 20 columns
        rows=[]
        for d,Z in ((4,l),(2,t)):
            for I in combinations(range(1,7),d):
                for z in range(2):
                    row=[]
                    for J in pairs:
                        hi,lo=(I,J) if d==4 else (J,I)
                        if set(lo)<=set(hi):
                            x,=set(hi)-set(lo)
                            row.append((-1)**hi.index(x)*Z[z,x-1])
                        else:row.append(0)
                    rows.append(row)
        ward=S.Matrix(rows)
        assert ward.rank()==18
        assert (ward*S.Matrix([[u[j],v[j]] for j in pairs])).applyfunc(S.expand)==S.zeros(len(rows),2)
    def V(i,j):return S.expand(u[i]*v[j]+v[i]*u[j])
    def chain(i,j):return a(i,1)*b(1,j)+a(i,2)*b(2,j)
    def rival(i,j):return S.expand(u[i]*u[j]*chain(5,6)+v[i]*v[j]*chain(6,5))
    D=((3,4,5),(3,4,6));P=((2,3,5),(2,3,6))
    X,Y,Z,K=[S.expand(a(3,i)*b(i,1)) for i in (5,6,4,2)]
    assert S.expand(K+X+Y+Z)==0
    assert V(*D)==S.expand(a(3,4)**2*b(1,2)**2)
    assert V(*P)==S.expand(2*X*Y-K*Z)
    assert rival(*D)==0
    # All 400 components have been encoded. Generic local p4 reference
    # projections force zero coefficients of the u*u and v*v directions.
    for i,w,h in [(D[0],u,v),(D[1],v,u)]:
        assert w[i]!=0 and h[i]==0
    return [V(*D),V(*P),rival(*P)]
def real_fixture(simple,swap):
    r=S.sqrt(2)
    energies=[(R(15,4),3,R(9,4)),(5,4,-3),(6,-6,0),(R(5,4),-1,R(3,4))] if simple else [
        (5,3,4),(5,4,-3),(6,-6,0),(r,-1,-1)]
    if swap:energies[1],energies[2]=energies[2],energies[1]
    energy=sum(t for t,x,z in energies)
    assert sum(x for t,x,z in energies)==sum(z for t,x,z in energies)==0
    assert all(t**2==x**2+z**2 for t,x,z in energies)
    states=[(-energy/2,0,-energy/2),energies[0],(-energy/2,0,energy/2),*energies[1:]]
    # No two- or three-leg pole at either fixture.
    for n in [2,3]:
        for subset in combinations(states,n):
            e,x,z=map(sum,zip(*subset))
            assert S.simplify(e**2-x**2-z**2)!=0
    # Use a little-group rescaling on leg 6 of the irrational fixture (scalar in both projections).
    ll=[];tt=[]
    for i,(e,x,z) in enumerate(states):
        if i==2:u=[0,S.sqrt(energy)];v=[0,-S.sqrt(energy)]
        elif i==0:u=[S.sqrt(energy),0];v=[-S.sqrt(energy),0]
        elif not simple and i==5:u=[1,-r-1];v=[r-1,-1]
        else:
            h=S.sqrt(e+z);u=v=[h,x/h]
        ll.append(u);tt.append(v)
    D,P,C=[S.simplify(x/energy**2) for x in check(ll,tt,simple)]
    print('rational',simple,'swap',swap,'D P rival ratio',D,P,C,S.simplify((P/D)**2))
    if simple:
        assert (abs(D),abs(P),abs(C))==((9,10,364) if swap else (3,0,24))
    else:
        assert abs(D)==(6 if swap else 2)
        assert abs(P)==(10 if swap else 0)
    return D,P,C
if __name__=='__main__':
    for swap in [False,True]:
        for r in [True,False]:real_fixture(r,swap)
    rng=Random(142)
    tests=0
    while tests<32:
        L=S.Matrix(2,6,[rng.randint(-8,8) for _ in range(12)])
        if L[:,4:].det()==0:continue
        T=S.Matrix(2,4,[rng.randint(-8,8) for _ in range(8)])
        T=T.row_join((-L[:,4:].inv()*L[:,:4]*T.T).T)
        if any(M[:,list(p)].det()==0 for p in combinations(range(6),2) for M in (T,L)):continue
        check(L.T.tolist(),T.T.tolist(),True)
        tests+=1
    print(tests,'exact generic tests, one-index Ward rank 18 of 20')
