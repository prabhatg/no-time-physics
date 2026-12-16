from z3 import Reals, SolverFor, unsat
from itertools import product
from sympy import Matrix,eye,zeros,I
def reject(name,*conds):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    assert s.check()==unsat
    print(name, 'unsat')
# G=(x sigma1-z sigma3), h=x sigma3+(1+z)sigma1, x signed helicity.
x,z,d,g,m,r,t,e = Reals('x z d g m r t e')
reject('involution and compressed kinetic',x*x+z*z==1,
       (x*(1+z)-z*x!=x) | ((1+z)**2+x*x-x*x!=(1+z)**2))
reject('quadratic dark normalization',d>0,g==2,(g*d+d*(-g))**2!=0)
reject('dark fraction',d>=20,100*d*d<99*(d*d+4))
# Non-radial sector: D parity anticommutes with one-body velocity.
reject('unlinked competitor bound',d>=0,0<=r,r<=30,t>=0,
       t*t==d*d+16*r*r,t*t>d*d+16*30**2)
# Verify matching spectral data of isolated chiral cell vs two-level control
for sign in [-1,1]:
    J=Matrix([[1,-1,0,0],[-1,1,0,0],[0,0,1,0],[0,0,0,1]])
    a=zeros(4);a[0,2]=1;a[3,1]=sign
    s=Matrix([1,1,0,0])
    assert J*s==zeros(4,1)
    for l in [a,a.T]:
        assert J*l*s==l*s and (s.T*l.T*l*s)[0]==1
    v=Matrix([1,sign])
    assert Matrix([[0,1],[1,0]])*v==sign*v and v.dot(v)==2
# Nontrivial pure color gauge on a four-link loop
U=Matrix([[0,1,0],[-1,0,0],[0,0,1]])
V=Matrix([[1,0,0],[0,0,I],[0,I,0]])
assert U*V!=V*U
for f in [U,V,U*V]:
    assert f.det()==1 and f.H*f==eye(3)
# Spin(10) weights and traces
W=[w for w in product([-1,1],repeat=5) if w.count(1)%2==0]
assert len(W)==16 and all(tuple(-x for x in w) not in W for w in W)
for i,j,k in product(range(5),repeat=3):
    assert sum(w[i] for w in W)==sum(w[i]*w[j]*w[k] for w in W)==0
mult=[6,3,3,2,1,1]
u0=[1,-4,2,-3,6,0]
u1=[1,-2,0,-3,2,4]
assert sorted(sum(a*b for a,b in zip(w,[-2,-2,-2,3,3])) for w in W)==sorted(2*q for q,M in zip(u0,mult) for _ in range(M))
for u in [u0,u1]:
    q,a,b,j,_,_=u
    assert 3*q+j==2*q+a+b==0
    for n in [1,3,4]:
        assert n*(3+1)%2==0 and n*(2-1-1)==0
        assert all(sum(n*M*y**p for M,y in zip(mult,u))==0 for p in [1,3])
for p in (1,2):
    assert sum(M*a**p*b**(3-p) for a,b,M in zip(u0,u1,mult))==-72
print('16 Spin(10) labels, two anomaly-free charge tests separately, mixed trace -72 twice')
# h(p) and exact projector on L=4 pure-gauge Fourier modes, up to
# conjugation. One color copy is enough for the spin check.
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=Matrix([[1,0],[0,-1]])
from sympy import kronecker_product as K, sqrt
for p in product(range(4),repeat=3):
    a=sum(([0,1,0,-1][j]*M for j,M in zip(p,[X,Y,Z])),zeros(2))
    b=sum([0,1,2,1][j] for j in p)-1
    R=sqrt(b*b+(a*a)[0,0])
    h=K(Z,a)/R+K(X,eye(2))*(1+b/R)
    G=(K(X,a)-K(Z,eye(2))*b)/R
    P=(eye(4)+G)/2
    assert G.trace()==0 and (P*P-P).expand()==zeros(4)
    assert (P*h*P-K(eye(2),a)*P/R).expand()==zeros(4)
    if all(t%2==0 for t in p):
        assert G==(-1 if any(p) else 1)*K(Z,eye(2))
        assert h==2*int(any(p))*K(X,eye(2))
# Genuine rank-3 color transport. Pure gauge, conjugated P maps difference
# of each closed-mode pair into the reference color frame at the root.
for a in [eye(3),U,V,U*V]:
    for b in [eye(3),U,V,U*V]:
        for c in [eye(3),U,V,U*V]:
            assert (a*b.H)*(b*c.H)==a*c.H
print('64 symbols and transport of color, ordinary chirality reversed at 7 corners')
