"""Exact static harmonics, time step, rank example and information degeneracy."""
from itertools import product,combinations
import sympy as s
import numpy as np
from flint import arb as A
x,y,z=s.symbols('x y z')
p=x,y,z
R=s.sqrt(sum(a*a for a in p))
def C(n):return sum(a**n for a in p)/R**n
def D(g,n):return sum(s.diff(g,a,n) for a in p)
K2=(5*C(4)-3)/8
K4=-21*C(6)/4+175*C(4)/24-s.Rational(17,8)
assert s.simplify(-R**3*D(R,4)/24-K2)==0
assert s.simplify(R**5*(-D(1/R,4)/72+D(R,6)/180)-K4)==0
for n in (1,2,3):
    print('active axes K2 K4',n,*[K.subs(dict(zip(p,[1]*n+[0]*(3-n)))) for K in (K2,K4)])
a,b,c=s.symbols('a b c')
for l in [2,4]:
    J=s.Matrix([[l,1],[-s.Rational(l,l+2),-s.Rational(1,l+2)]])
    F=J.T*s.diag(a,b)*J
    assert s.factor(F.det())==0
    print('power, timing and threshold log-a information for fixed coefficient',l,F[0,0])
roots=[tuple(int(i==k)+r*int(j==k) for k in range(3)) for i,j in combinations(range(3),2) for r in (-1,1)]
assert s.Matrix(roots).T*s.Matrix(roots)==4*s.eye(3)
# A free bright block
for m in [0,.5,1.5]:
    u=.5-m*m/6
    al=(np.arccos(u-.5)+np.arccos(u+.5))/2
    be=(np.arccos(u-.5)-np.arccos(u+.5))/2
    j=np.tile([np.cos(be/2),np.sin(be/2)],6)/np.sqrt(6)
    k=np.array(roots)@np.array([.21,.31,-.7])
    v=np.zeros((12,12),complex)
    for i,t in enumerate(k):
        w=np.exp(1j*t)*np.sin(al)
        v[2*i:2*i+2,2*i:2*i+2]=[[np.cos(al),w],[w.conjugate(),-np.cos(al)]]
    U=v@(2*np.outer(j,j)-np.eye(12))
    assert np.max(abs(U.conj().T@U-np.eye(12)))<1e-13
    q=np.linalg.eigvals(U).real
    c=u+np.cos(k).sum()/12
    assert np.sum(abs(q-c)<1e-10)==2 and np.sum(abs(abs(q)-1)<1e-10)==10
    print('mass target cosine dispersive flat',m,'%.8f'%c,2,10)
