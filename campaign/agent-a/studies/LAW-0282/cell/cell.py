"""Exact local monomer, Haar, and support checks for the mixed 4-simplex."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations, combinations_with_replacement as pairs
from math import factorial as fac
from collections import Counter
import numpy as np
import sympy as S
import z3

# Root is the unique degree-four site. V has 4 edges, R adds the triangle chord.
sites=range(5)
edges=list(combinations(sites,2))
def star(i):return sum(1<<j for j,e in enumerate(edges) if i in e)
V={star(i):i for i in sites}
R={star(i)|(1<<j):(i,e) for i in sites for j,e in enumerate(edges) if i not in e}
assert len(V)==5 and len(R)==30
def degrees(v,r):
    g=[0]*5
    for a in v:
        i=V[a]
        for j in sites:g[j]+=4 if j==i else 1
    for a in r:
        i,e=R[a]
        for j in sites:g[j]+=2 if j==i else 0 if j in e else 1
    return g
survivors=[]
for a,b in [(1,1),(2,0),(0,2),(1,2),(2,2)]:
    count=Counter()
    for v,r in product(pairs(V,a),pairs(R,b)):
        par=0
        for t in v+r:par^=t
        if par:continue
        count['parity']+=1
        d=degrees(v,r)
        if max(d)>8 or any(m%2 for m in d):continue
        count['monomer']+=1
        if a==b==2:
            if v[0]!=v[1]:
                assert set(V[u] for u in v)==set(R[u][0] for u in r) and R[r[0]][1]==R[r[1]][1]
                continue
            assert V[v[0]] in R[r[0]][1]
            survivors.append((v,r))
    print('powers',a,b,'parity',count['parity'],'monomer',count['monomer'])
assert len(survivors)==60

# Exact Clifford and exterior calculation for transverse f spokes 01 and 02.
# Every matrix used is monomial with entries ±1, ±i. All final sums integral.
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
quats=[I,1j*X,1j*Y,1j*Z]
basis=[q*s for q,s in product(quats,(1,-1))]
g=[np.block([[np.zeros((2,2)),q],[q.conj().T,np.zeros((2,2))]]) for q in quats]
def sgn(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
eps=np.zeros((4,)*4,dtype=int)
for p in permutations(range(4)):eps[p]=sgn(p)
def parity(m,n):
    if m&n:return 0
    return (-1)**sum((m>>i).bit_count() for i in range(n.bit_length()) if n>>i&1)
def f(site,a):
    out=Counter()
    for u,v,c in [(0,site,1),(site,0,-1)]:
        for i,j in zip(*g[a].nonzero()):
            m=1<<(8*u+int(i));n=1<<(8*v+4+int(j))
            out[m|n]+=parity(m,n)*c*g[a][i,j]
    return out
def times(p,q):
    r=Counter()
    for m,x in p.items():
        for n,y in q.items():
            if m&n:continue
            r[m|n]+=parity(m,n)*x*y
    return {k:x for k,x in r.items() if x}
# determinant normalized to the full bare mass polynomial
def mass(m):
    v=1
    for site,a in product(range(3),range(4)):
        p=17<<(8*site+a)
        if p&m==p:continue
        if p&m:return 0
        v*=parity(m,p)
        m|=p
    return v
assert mass(0)==1
# reference H_cd=1, H_dc=−1, all other components zero
def two(c,d):
    op=Counter(times(f(1,c),f(2,d)))
    op.subtract(times(f(1,d),f(2,c)))
    return op
def pair(p,q):
    return sum(mass(k)*v for k,v in times(p,q).items())
ab=list(combinations(range(4),2))
ops=[two(*indices) for indices in ab]
gram=np.array([[pair(p,q) for q in ops] for p in ops])
assert np.array_equal(gram,96*np.eye(6))
print('pair gram diag',gram.real.diagonal().astype(int).tolist())
def block(x,y):return np.block([[x,np.zeros((2,2))],[np.zeros((2,2)),y]])
HH=[]
for u,v in product(basis,repeat=2):
    p=block(u,v)
    F=np.array([[0 if a==b else -np.trace(g[a]@g[b]@p)/2 for b in range(4)] for a in range(4)])
    assert np.array_equal(F,-F.T)
    H=np.einsum('abcd,ab->cd',eps,F)
    assert (H.imag==0).all() and (H.real==H.real.astype(int)).all()
    HH.append([int(H.real[key]) for key in ab])
cov=np.array(HH).T@np.array(HH)
assert np.array_equal(cov,128*np.eye(6))
print('H variance',Q(int(cov[0,0]),64),'identity holonomy H',HH[0])
cur=Q(int(np.sum(cov*gram).real),64*2*30**2)
vol=Q(2**4*fac(4)**2,2*120**2)
print('volume and curvature rooted',vol,cur,'whole',5*vol,30*cur)
assert (vol,cur)==(Q(8,25),Q(16,25))

# Determinant for two repeated stars on different centers with two shared leaves.
# Reduced source symbols u=|t_p|², d=|t_j|², l,m,x,y the four other squared norms.
d,l,m,x,y=S.symbols('d l m x y')
a=1+d+l+m
b=1+x+y
c=l*x+m*y
# After extracting [u] the linear quaternion inner product integrates to zero.
# Average the two chiral contributions by exact cubature. If dot(q1,q2)=D then
# |Q|²=c+2√(lmxy)D. No fourth moments remain at this order.
q8=[tuple(i*(1 if j==k else 0) for j in range(4)) for i,k in product([-1,1],range(4))]
dot=lambda p,q:sum(x*y for x,y in zip(p,q))
def mul(p,q):
    x,y,z,w=p;a,b,c,d=q
    return (x*a-y*b-z*c-w*d,x*b+y*a-z*d+w*c,x*c+y*d+z*a-w*b,x*d-y*c+z*b+w*a)
# χ=Re(Q_R Q_L). Sum χ,χD_L,χD_R,χD_LD_R at independent input monomials.
mom=Counter()
for L,M,N,P in product(q8,repeat=4):
    for t,value in enumerate([1,dot(L,M),dot(N,P),dot(L,M)*dot(N,P)]):
        mom[t]+=value
        for j,(u,v) in enumerate(product([L,M],[N,P])):
            mom[t,j]+=value*mul(v,u)[0]
assert mom[0]==4096 and all(value==0 for key,value in mom.items() if key!=0)
print('chiral cubature',mom[0],'mixed moments vanish')
# Independent actual Schur determinant on signed basis rotations at nontrivial source magnitudes.

for L,M,N,P in product(quats,repeat=4):
    C=block(2*L+3*M,2*N+3*P)
    H=2*g[0]
    test=np.block([[15*np.eye(4),H+C],[-H+C.conj().T,3*np.eye(4)]])

    A=2*L+3*M;B=2*N+3*P
    def norm(A):return int((A@A.conj().T)[0,0].real)
    v=(49-norm(A))*(49-norm(B))+4*norm(B.conj().T-A)
    assert S.Matrix(test.astype(complex).tolist()).applyfunc(lambda z:S.Integer(round(complex(z).real))+S.I*S.Integer(round(complex(z).imag))).det()==v*v
print('integer Gaussian Schur tests',4**4)
coef=int(S.Poly(4*a*b*(a*b-c)**2,d,l,m,x,y).coeff_monomial(d*l*m*x*y))
ratio=Q(coef,24*12)
mixed=len(survivors)*vol*cur*ratio
print('shared coefficient ratio',coef,ratio)
print('doubled contribution and provisional cumulant',mixed,mixed-(5*vol)*(30*cur))
assert coef==88

# Reduced parity checks extending to any simple simplicial complex.
def check(name,goal,*rules):
    s=z3.Solver();s.add(*rules);res=s.check()
    print(name,res)
    assert res==goal
d1,j,k=z3.Ints('d1 j k')
check('R root remains branching',z3.unsat,d1>=0,d1<=2,j>=0,j<=d1,4+d1-2*j<=1)
check('same root no outer chord mismatch',z3.unsat,k>=0,k<=2,4-2*k==4,k>0)
check('cubic root-degree witness',z3.sat,d1==4,j==2,2*d1-2*j==4)
check('odd R',z3.unsat,d1>=0,j>=0,(4*d1+5*(2*j+1))%2==0)
