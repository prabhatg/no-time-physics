from z3 import Reals, SolverFor, unsat
from fractions import Fraction as F
from itertools import product
def test(name,*conds):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    assert s.check()==unsat
    print(name,'unsat')
r,q,u,v,t=Reals('r q u v t')
test('complement',r>=0,10**6*r<=1,100*u>=1,v<=1152*r,1000*(u-2*v)<=7)
test('linear splitting',r>0,10**6*r<=1,4*u>=r,v<=6*r*r,5*(u-2*v)<=r)
test('active budget',r>0,r<=1,u<=F(9,32)*r*r,v<=F(27,384)*r**3,
     4*(2*v+4*u)>6*r*r)
test('total extra flux',q-24==0,q==0)
test('three-face product',r==u-v,q==v-t,r+q!=u-t)
test('matched perimeter rejection',32*q==29,100*(q-q*q)<=1)
assert 2304*F(7,4)*F(22,7)/2**26<F(1,100)
assert F(7,4)*F(22,7)/2**26<F(1,10**7)
print('deterministic mesh implication spacing 2pi/2^26')
# exact Cartan and subgroup checks
w=[v for v in product([-1,1],repeat=5) if v.count(1)%2==0]
assert len(w)==16
for i,j,k in product(range(5),repeat=3):
    assert sum(v[i] for v in w)==sum(v[i]*v[j]*v[k] for v in w)==0
A=(1,-4,2,-3,6,0);B=(1,-2,0,-3,2,4)
M=(6,3,3,2,1,1)
Y=[sum(a*b for a,b in zip(v,[-2,-2,-2,3,3]))//2 for v in w]
assert sorted(Y)==sorted(a for m,a in zip(M,A) for j in range(m))
for u0 in [A,B]:
    a,b,c,d,_,_=u0
    for n in (1,3,4):
        assert n*(2*a+b+c)==n*(3*a+d)==n*4%2==0
        assert all(sum(n*m*v**p for m,v in zip(M,u0))==0 for p in (1,3))
for p in (1,2):assert sum(m*a**p*b**(3-p) for m,a,b in zip(M,A,B))==-72
print('Cartan and two separate assignments pass, mixed traces -72 each')
# Kinetic flux controls on triplets
import sympy as s
I=s.I
om=(-1+s.sqrt(3)*I)/2
C=s.diag(1,om,om.conjugate())
S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
assert (C*S*C.H*S.H-om*s.eye(3)).expand()==s.zeros(3)
P=s.Matrix(3,3,s.symbols('p0:9'))
assert s.Matrix(list(C**4*P-P*C**4)+list(S**4*P-P*S**4)).jacobian(list(P)).expand().rank()==8
print('flux omega, holonomy commutant dimension 1')
# Pauli trace identity for negative-eigenvalue projector
X=s.Matrix([[0,1],[1,0]])
Yp=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
th,ph=s.symbols('theta phi',real=True)
D=(s.eye(2)-s.sin(th)*s.cos(ph)*X-s.sin(th)*s.sin(ph)*Yp-s.cos(th)*Z)/2
assert (D*D-D).applyfunc(s.trigsimp)==s.zeros(2)
U,V=D.diff(th),D.diff(ph)
assert s.trigsimp(I*(D*(U*V-V*U)).trace()-s.sin(th)/2)==0
assert s.integrate(s.sin(th)/2,(th,0,s.pi))==1
print('negative Pauli ground projector, oriented sphere integral +1')
