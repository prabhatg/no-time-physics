"""Exact Gaussian-integer Clifford check, Arb ghost poles and numerical walk."""
import numpy as np
from functools import reduce
from flint import arb as A,ctx
ctx.prec=192
I=np.eye(2); Z=np.diag([1,-1])
g=[reduce(np.kron,[Z]*i+[q]+[I]*(3-i)) for i in range(4)
   for q in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]))]
E=np.eye(16)
for i,u in enumerate(g):
    assert np.array_equal(u,u.conj().T)
    for j,v in enumerate(g):
        assert np.array_equal(u@v+v@u,2*E*(i==j))
chi=reduce(np.matmul,g)
assert chi.trace()==0 and all(not (chi@v+v@chi).any() for v in g)
print('8 Clifford generators, 16 components, 64 anticommutators, chi trace zero')
for s in (-1,1):
    lo=A(0); hi=A(1)
    for _ in range(125):
        x=(lo+hi)/2
        d=2*(1+s*x)*(1-x*x)**2-x*x
        if d>0: lo=x
        else:
            assert d<0
            hi=x
    x=lo.union(hi)
    t=((1+x)/(1-x)).log()
    deriv=-s*t.sinh()*(1-x*x)/2*(s-x*(1+x*x)/(1-x*x)**3)
    weight=-s/deriv
    assert weight<0
    print('ghost s E exp(-E) residue',s,*(r.str(14) for r in (t,(-t).exp(),weight)))
# Six arcs, tau=1/2 and m=0. y-polarized Fourier perturbation
J=np.tile([np.sqrt(3)/2,.5],3)/np.sqrt(3)
R=2*np.outer(J,J)-np.eye(6)
l=np.array([0,0,-.5,np.sqrt(3)/2,0,0])
def shift(k):
    B=np.zeros((6,6),complex)
    for i,p in enumerate(k):
        c=np.exp(1j*p)*np.sqrt(3)/2
        B[2*i:2*i+2,2*i:2*i+2]=[[.5,c],[c.conjugate(),-.5]]
    return B
for q in (.125,.75,1.5):
    S=shift([-q,0,0])
    c=(3+np.cos(q))/4
    om=np.arccos(c)
    lam=np.exp(-1j*om)
    v=(J-lam*S@J)/(np.sqrt(2)*np.sin(om))
    assert np.linalg.norm(S@R@v-lam*v)<1e-12
    assert np.linalg.norm(shift([-2*q,0,0])@R@l-l)<1e-12
    d=np.zeros_like(S); d[2,3]=1j*np.sqrt(3)/2; d[3,2]=-d[2,3]
    m2=abs(v.conj()@d@R@l)**2
    assert abs(m2-1/(8*np.cos(om/2)**2))<1e-12
    print('q and transition factor %.3f %.10f'%(q,m2))
# Clifford monomials are a trace-orthogonal basis. Identify the commutant
# of the even algebra from generator products g0 gj.
basis=[reduce(np.matmul,[u for i,u in enumerate(g) if k>>i&1],E) for k in range(256)]
M=np.array(basis).reshape(256,256)
assert np.array_equal(M@M.conj().T,16*np.eye(256))
comm=[k for k,U in enumerate(basis) if all(np.array_equal(U@g[0]@v,g[0]@v@U) for v in g[1:])]
assert comm==[0,255]
print('commuting even-algebra basis labels',comm,'chiral ranks',int((E+chi).trace().real/2),int((E-chi).trace().real/2))
