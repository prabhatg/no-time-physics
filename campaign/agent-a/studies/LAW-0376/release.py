"""Released ports, arbitrary positive gains. Exact arithmetic."""
import sympy as m
from itertools import product
Q=m.Rational
K=m.Matrix([[2,-1],[-1,2]])
u=m.Matrix([1,-1])
D=m.diag(1,2)
def records(S,drift=False,mix=False):
    R={}
    for i,j in product(range(2),repeat=2):
        A=(S+m.diag(i,2*j)).inv()
        G=m.diag(2+i+j,3+i+2*j) if drift else m.diag(2,3)
        W=7*A
        if mix:W+=A*u*u.T*A
        R[i,j]=G*W*G
    return R
def two(R):
    H=R[0,0].inv()
    L=R[1,1].inv()-H
    if L[0,1]!=0:return None
    if min(L[0,0],L[1,1])<=0:return None
    M=m.diag(m.sqrt(1/L[0,0]),m.sqrt(2/L[1,1]))
    return M*H*M
def four(R):
    if all(F[0,1]==0 for F in R.values()):return "zero"
    if any(F[0,1]==0 for F in R.values()):return None
    z={k:F[0,0]*F[1,1]/F[0,1]**2 for k,F in R.items()}
    h,x,y,t=(z[i] for i in [(0,0),(1,0),(0,1),(1,1)])
    l=t-x-y+h
    if h*t!=x*y or l<=0:return None
    c=-m.sign(R[0,0][0,1])*m.sqrt(2/l)
    A=m.Matrix([[h/(x-h),c],[c,2*h/(y-h)]])
    if not A.is_positive_definite:return None
    if any(m.sign(F[0,1])!=-m.sign(c) for F in R.values()):return None
    return A
for c in [Q(1,3),-Q(1,3),0]:
    S=m.Matrix([[3,c],[c,3]])-K.inv()
    assert two(records(S))==S
    V=records(S,True)
    assert two(V)!=S
    Z=four(V)
    if S[0,1]==0:
        assert Z=="zero"
        k=g=0
    else:
        assert Z==S
        k=Z[0,1]
        g=Z.inv()[0,1]
    assert g==S.inv()[0,1] and k+Q(1,3)==c
    alias=four(records(S,True,True))
    if k==0:
        assert alias==S+m.ones(2)/7
        print("mixture survives entire grid, apparent transfer",alias.inv()[0,1])
        print("one-port excess kurtosis",-2/(7*S[0,0]+1)**2)
    else:assert alias is None
    print('contact, relaxed cross, released transfer, clamped cross work',c,k,g,-k)
    print('two stable pass, two drifting flag or miss, grid drifting pass, mixture alias',alias is not None)
# load grid in a physical circuit, nF
A=m.Matrix([[5,-2,0,0],[-2,5,-2,0],[0,-2,5,-2],[0,0,-2,5]])
S=A.inv().extract([0,3],[0,3]).inv()
assert four(records(S,True))==S
print('equal 2nF links, effective a b c',S[0,0],S[1,1],S[0,1])
for i,j in product(range(2),repeat=2):
    print('loads nF and r squared',i,2*j,S[0,1]**2/(S[0,0]+i)/(S[1,1]+2*j))
assert A.inv()[0,3]==S.inv()[0,1]
print('held-out initial microvolts per pC',1000*S.inv()[0,1])
# Direct and mediated contributions can be redistributed even with positive elements.
print('support split',S-m.Matrix([[1,-1],[-1,1]])/10)
assert (S-m.Matrix([[1,-1],[-1,1]])/10).is_positive_definite
assert records(S,True)==records(S-m.Matrix([[1,-1],[-1,1]])/10+m.Matrix([[1,-1],[-1,1]])/10,True)
