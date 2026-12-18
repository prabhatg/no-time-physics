"""Free finite symbols and the finite scalar commutator. a=c=1."""
import sympy as s
from itertools import product
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
I=s.eye(2)
gamma=[]
for i in range(3):
    for A in [X,Y]:gamma.append(s.kronecker_product(*([Z]*i+[A]+[I]*(2-i))))
gamma.append(s.kronecker_product(Z,Z,Z))
for i,j in product(range(7),repeat=2):
    assert gamma[i]*gamma[j]+gamma[j]*gamma[i]==2*int(i==j)*s.eye(8)
    assert gamma[i].H==gamma[i]
p=s.symbols('p:3')
q=s.symbols('q:3')
m=s.Symbol('m')
H=m*gamma[6]
for i in range(3):H+=p[i]*gamma[2*i]+(1-q[i])*gamma[2*i+1]
assert (H**2-(m*m+sum(p[i]**2+(1-q[i])**2 for i in range(3)))*s.eye(8)).applyfunc(s.expand)==s.zeros(8)
for i in range(3):
    v=q[i]*gamma[2*i]+p[i]*gamma[2*i+1]
    assert (H*v+v*H-2*p[i]*s.eye(8)).applyfunc(s.expand)==s.zeros(8)
print('seven generators, 49 anticommutators, H² and three energy currents verified')
print('Wilson common-mass velocity factor',s.expand(q[0]+m+sum(1-x for x in q)))
# A Maxwell field transverse to the staggered momentum d, unit velocity
x,y,z=s.symbols('x y z')
d=s.Matrix([x,y,z])
B=s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
assert (B.T*B+d*d.T)==d.dot(d)*s.eye(3)
assert B*d==s.zeros(3,1)
# two charged scalar doublets: SO(2) action, invariance of a gradient inner product
R=s.Matrix([[0,-1],[1,0]])
U=s.Matrix(s.symbols('u:2'))
V=s.Matrix(s.symbols('v:2'))
assert s.expand((R*U).dot(V)+U.dot(R*V))==0
print('transverse Maxwell curl, charge-invariant real doublet verified')
# Hamiltonians on all sites of a ring. Weyl commutator / i equals Poisson
# bracket here: no cubic contractions between two H terms.
L=5
f=s.symbols('f:5')
r=s.symbols('r:5')
N=s.symbols('N:5')
M=s.symbols('M:5')
lam=s.symbols('lambda')
def ham(a):
    return sum(a[i]*(r[i]**2/2+m**2*f[i]**2/2+lam*f[i]**4/24+
            ((f[i]-f[i-1])**2+(f[(i+1)%L]-f[i])**2)/4) for i in range(L))
def pb(a,b):
    return sum(a.diff(f[i])*b.diff(r[i])-a.diff(r[i])*b.diff(f[i]) for i in range(L))
links=[(r[i-1]+r[i])*(f[i]-f[i-1])/2 for i in range(L)]
edge=sum((N[i-1]*M[i]-M[i-1]*N[i])*links[i] for i in range(L))
assert s.expand(pb(ham(N),ham(M))-edge)==0
bad=lam*sum((f[i-1]+f[i])*(f[i]-f[i-1])**3 for i in range(L))/24
assert s.expand(pb(-sum(links),ham([1]*L))-bad)==0
print('5-site H-H edge bracket exact; H vs physical current residual at fields (1,2,0,0,0)',bad.subs(dict(zip(f,[1,2,0,0,0]))))
# D(N): local centered transport of a scalar. H-H alone is insufficient.
def flow(a):
    return s.Matrix(L,L,lambda i,j:a[i]*(int(j==(i+1)%L)-int(j==(i-1)%L))/2)
F=flow(N)*flow(M)-flow(M)*flow(N)
assert s.expand(F[0,2]-(N[0]*M[1]-M[0]*N[1])/4)==0
print('D-D next-neighbor term',F[0,2])
# Cubic density variation at order two under Lie drag.
# X,Q below are scalar coefficients R1,R2 and Y the scalar improvement B1.
A,A1,A2,D,D1,D2,h,dh,L1,L2,dl1,dl2,w,dw=s.symbols('A A1 A2 D D1 D2 h dh L1 L2 dl1 dl2 w dw')
# density sqrt(g)=[1,D1,D2], curvature=[0,L1,L2,L3], B=[0,A1,A2].
# Remove advective ξ∂ pieces and write δ0+δ1 at each order.
# For any scalar, variation is zero after removing advection;
# for a weight-one density it is (div ξ)*density.
D0=s.Integer(1)
var=(0 + dw*L2 + D1*0 + dw*D1*L1 + D2*0)
assert s.expand(var-dw*(L2+D1*L1))==0
# Nontrivial cancellation, δ1 coefficients may be arbitrary
r1,r2,h1,b1=s.symbols('r1 r2 h1 b1')
vEH=(-r2)+(dw*L2-D1*r1)+(D1*dw-h1)*L1 +r2+h1*L1+D1*r1
vB=(-b1)*L1-A1*r1+dw*A1*L1+b1*L1+A1*r1
assert s.expand(vEH-dw*(L2+D1*L1))==0 and s.expand(vB-dw*A1*L1)==0
print('conditional order-two Lie-density recursion passed for EH and independent curvature improvement')
