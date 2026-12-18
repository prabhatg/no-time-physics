"""Exact integer basis, Wilson Fock spectrum, and exploratory site-control checks."""
from itertools import product, combinations
from math import gcd
from collections import Counter
import sympy as s

K=s.diag(1,1,-1,-1)
q=s.Matrix([3,4,5,0])
L=s.Matrix([[1,-2,1,2],[2,1,-2,1]])
T=s.Matrix([[1,-1,0,1],[1,1,-1,0],[0,1,-1,-1],[-1,0,1,-1]])
assert L*q==s.zeros(2,1) and L*K*L.T==s.zeros(2,2)
assert T*K*T.T==K and abs(T.det())==1
assert T*q==s.Matrix([-1,2,-1,2])
B=s.Matrix([[1,0,-1,0],[0,1,0,-1]])
assert B*T==L
V=T.T*T
assert V.is_positive_definite
def index(M):
    return gcd(*(int(M[:,j].det()) for j in combinations(range(4),2)))
assert index(L)==1 and index(s.diag(2,1)*L)==2
assert (L*s.Matrix([3,4,5,1]))==s.Matrix([2,1])
assert set(q[:2]).isdisjoint(q[2:]) and set(q[:2]).isdisjoint(-i for i in q[2:])
assert sum(a*a*k for a,k in zip(q,[1,1,-1,-1]))==0
print("null rank, primitive index, doubled index",L.rank(),index(L),index(s.diag(2,1)*L))
print("det T, paired charges",T.det(),list(T*q))
print("V",V.tolist())
for M in (L,B):
    print("dimensions in free coordinates",list((M*M.T/2).diagonal()))
# Construct in position space. The shift eigenvalues are e^{ik}.
A=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
sigX=s.Matrix([[0,1],[1,0]])
sigZ=s.diag(1,-1)
def H(m):
    return s.kronecker_product((A-A.T)/(2*s.I),sigZ)+s.kronecker_product((1+m)*s.eye(3)-(A+A.T)/2,sigX)
h=H(1)
assert h==h.H
z=s.Symbol("z")
poly=s.factor(h.charpoly(z).as_expr())
assert poly==(z-1)*(z+1)*(z**2-7)**2
assert len(H(0).nullspace())==2
print("single pair characteristic polynomial",poly)
# Fock eigenstates classified by excitation energies a+b sqrt(7).
# Removing occupied negative-energy orbitals gives the opposite charge.
modes=[(a,b,t*Q) for Q in (-1,2) for t in (1,-1) for a,b in [(1,0),(0,1),(0,1)]]
hist=Counter()
for occ in product((0,1),repeat=len(modes)):
    hist[tuple(sum(bit*w[j] for bit,w in zip(occ,modes)) for j in range(3))]+=1
assert sum(hist.values())==4096 and hist[0,0,0]==1
assert sum(n for (a,b,c),n in hist.items() if a==1 and b==0)==4
assert hist[1,0,0]==0 and hist[2,0,0]==2
print("Fock size, ground multiplicity, gap, neutral gap",sum(hist.values()),hist[0,0,0],1,2)
print("one mirror mass off, periodic ground multiplicity",2**len(H(0).nullspace()))
# Exploratory site blocks. Only |empty>, |full> mix. One-defect bonds are swaps.
for n in (15,16):
    print("Weyl labels, center phase of filled state",n,s.I**(2*n))
assert s.I**32==1 and s.I**30==-1
site=-sigX
assert site.eigenvals()=={-1:1,1:1}
assert sum(s.binomial(32,r) for r in range(1,32))==2**32-2
assert s.eye(2)-sigX==(s.eye(2)-sigX)**2/2
gap=1-6*s.Rational(1,12)
assert gap==s.Rational(1,2)
print("site Fock size, g=1, J=1/12, gap on periodic cubic array",2**32,gap)
