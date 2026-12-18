"""Exact exterior products. All complex scalar intermediates are Gaussian integers in the exact range of binary64."""
from collections import defaultdict
from itertools import permutations
from functools import lru_cache
from math import factorial
import numpy as np
from z3 import Solver, Int, unsat, sat

def signed(n):
    for p in permutations(range(n)):
        yield p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
sites=range(5)
P4=list(signed(4))
P5=list(signed(5))
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1])
g=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
id4=np.eye(4,dtype=complex)
def dag(M):
    return M.conj().T
def sign(m,n):
    # ∧ product in increasing bit order
    if m&n:return 0
    flip=0
    while n:
        b=n&(-n)
        n^=b
        flip^=(m//b).bit_count()&1
    return 1-2*flip
def wedge(left,right):
    ans=defaultdict(complex)
    for v,a in left.items():
        for w,b in right.items():
            s=sign(v,w)
            if s:ans[v|w]+=a*b*s
    return {m:c for m,c in ans.items() if c}
for a,b in permutations(range(4),2):
    assert np.array_equal(g[a]@g[b],-g[b]@g[a])
    assert np.array_equal(g[a]@g[a],id4)
def links(curved):
    U={(i,j):id4 for i,j in permutations(sites,2)}
    if curved:
        U[0,1]=g[0]@g[1]
        U[1,0]=dag(U[0,1])
    return U
def action(U,order=tuple(sites),S=None):
    if S is None:S=[id4]*5
    U={(i,j):S[i]@m@dag(S[j]) for (i,j),m in U.items()}
    @lru_cache(None)
    def f(i,j,a):
        out={}
        # bar psi_i, psi_i each have 4 independent components
        for r,s,T in [(i,j,g[a]@U[i,j]),(j,i,-U[j,i]@g[a])]:
            V=dag(S[r])@T@S[s]
            for b,c in zip(*V.nonzero()):
                m,n=1<<(8*r+int(b)),1<<(8*s+4+int(c))
                out[m|n]=sign(m,n)*V[b,c]
        return out
    @lru_cache(None)
    def pair(i,j,k,a,b):
        return wedge(f(i,j,a),f(i,k,b))
    vol,cur=defaultdict(complex),defaultdict(complex)
    for i in order:
        j,k,l,m=[s for s in order if s!=i]
        sgn=(-1)**order.index(i)
        # Exchange of any two neighbors gives two minus signs.
        for (a,b,c,d),eps in P4:
            for key,v in wedge(pair(i,j,k,a,b),pair(i,l,m,c,d)).items():
                vol[key]+=sgn*eps*24*v
    for p,s in P5:
        i,j,k,l,m=[order[lbl] for lbl in p]
        P=U[i,j]@U[j,k]@U[k,i]
        for (a,b,c,d),eps in P4:
            F=-np.trace(g[a]@g[b]@P)/2
            if F:
                for key,v in pair(i,l,m,c,d).items():
                    cur[key]+=s*eps*F*v
    for d in [vol,cur]:
        assert all(v.real==int(v.real) and v.imag==int(v.imag) and abs(v)<10**8 for v in d.values())
    return tuple({m:v for m,v in d.items() if v}for d in [vol,cur])
rot=[g[a]@g[b] for a,b in [(1,2),(2,3),(0,3),(0,2),(1,3)]]
for curved in [False,True]:
    U=links(curved)
    V,R=action(U)
    assert V and bool(R)==curved
    assert all(k.bit_count()==8 for k in V)
    assert all(k.bit_count()==4 for k in R)
    # Nonsingular rotations left multiply both transporters and spinors.
    assert action(U,S=rot)==(V,R)
    assert action(U,(1,0,2,3,4))==tuple({m:-v for m,v in p.items()} for p in [V,R])
    for name,P,div in [('V',V,120*24),('R',R,120)]:
        norm=sum(int(v.real)**2+int(v.imag)**2 for v in P.values())
        print(['flat','curved'][int(curved)],name,'terms',len(P),'numerator L2^2',norm,'denominator',div)
        if P:
            k=min(P)
            print('  first ordered bits',k,'Gaussian numerator',int(P[k].real),int(P[k].imag))
    print('  local rotations and odd relabel passed')
def query(label,goal,*rules):
    S=Solver()
    S.add(*rules)
    answer=S.check()
    print(label,answer)
    assert answer==goal
j,k,q=map(Int,'jkq')
degree=[j>=0,k>=0,8*j+4*k==40]
query('pure volume saturation even',unsat,*degree,k==0,j%2==0)
query('orientation invariant flat top coefficient nonzero',unsat,*degree,k==0,q!=0,q==-q)
query('mixed even orientation survivors',sat,*degree,j==2,k==6,(j+k)%2==0)
query('pure curvature parity survivors',sat,*degree,j==0,k==10,(j+k)%2==0)
# Curvature witness, coefficients here are a common imaginary unit times ±32.
def power(P,mask):
    # coefficient on a restricted set of variables mask, giving priority
    # to those variables. Exterior exponential, so no factorial left.
    if not mask:return {0:1}
    bit=mask&(-mask)
    out=defaultdict(int)
    for m,c in P.items():
        if not m&bit:continue
        if (m&0xffff)&~mask:continue
        for n,d in power(P,mask&~m).items():
            s=sign(m,n)
            if s:out[m|n]+=s*c*d
    return {m:c for m,c in out.items() if c}
def top(Q):
    A=power({m:c for m,c in Q.items() if m&255},255)
    B=power({m:c for m,c in Q.items() if m&65280},65280)
    C={m:c for m,c in Q.items() if not m&65535}
    Csq=wedge(C,C)
    assert all(int(c.real)%2==0 and c.imag==0 and abs(c)<10**8 for c in Csq.values())
    print('saturated 0,1 and remaining degree-8 term counts',len(A),len(B),len(Csq))
    full=(1<<40)-1
    total=abssum=0
    for m,c in Csq.items():
        for n,a in A.items():
            if n&m:continue
            l=full^(n|m)
            b=B.get(l)
            if b:
                term=int(c.real)//2*a*b*sign(m,n)*sign(m|n,l)
                total+=term
                abssum+=abs(term)
    print("absolute contributions after partial contractions",abssum)
    return total
control={(3<<(2*i))|(3<<(16+2*i)):1 for i in range(8)}
control.update({15<<32:1,15<<36:1})
assert top(control)==1
assert all(v.real==0 and abs(v.imag)==32 for v in R.values())
r=top({m:int(c.imag)//32 for m,c in R.items()})
print('Berezin exp(R) coefficient in units (4i/15)^10',r)
