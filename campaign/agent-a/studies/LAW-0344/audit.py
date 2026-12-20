"""Quadrature and finite-block checks for the independent covariance audit."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import sin, pi, sqrt

def row(*xs):
    print(' '.join('%.10g' % x for x in xs))

def positive(A):
    v,E=np.linalg.eigh(A)
    return (E*np.maximum(0,v))@E.conj().T

u,w=leggauss(32)
print("T omega SJ/vac even odd numerical, exact, relative gate")
for T,q in [(1,1),(1,2),(1,pi),(2,1),(4,1),(8,1)]:
    bounds=[-T/2,-.45,.45,T/2]
    t=np.concatenate([a+(u+1)*(b-a)/2 for a,b in zip(bounds,bounds[1:])])
    p=np.sqrt(np.concatenate([w*(b-a)/2 for a,b in zip(bounds,bounds[1:])]))
    f=p*np.maximum(0,1-(t/.45)**2)**4
    comm=p[:,None]*np.sin(q*(t[:,None]-t[None,:]))*p[None,:]/q
    W=positive(1j*comm)
    ratios=[]
    for g in (f,t*f):
        vac=abs((p*np.exp(1j*q*t))@g)**2/(2*q)
        ratios.append((g@W@g).real/vac)
    R=sqrt((q*T-sin(q*T))/(q*T+sin(q*T)))
    assert np.max(np.abs(np.array(ratios)-[R,1/R])) < 1e-10
    row(T,q,*ratios,R,1/R,int(max(abs(r-1) for r in ratios)<.01))

print("h exponent leakage total")
for h in [.25,.0625,.015625]:
    for j in [1,2,3]:
        e=h**j
        Delta=np.array([[0,1],[-1,0]])
        W=np.diag([e,.5+.25/e])+.5j*Delta
        assert np.linalg.eigvalsh(W).min()>=-1.e-10 and np.max(abs(W-W.T-1j*Delta))<1.e-10
        v=np.array([1,h])
        row(h,j,h*h*(.5+.25/e),(v@W@v).real)

print("T D/T minor bound per site, target")
for T in (1,2,4,8):
    for ratio in (1,2,4):
        D=T*ratio
        r=T*(1+u)/2
        prob=(T/2)*np.dot(w,(1-r/T)*2*r/D**2)
        bound=.75*D**2*prob/3
        assert abs(bound-T*T/12)<1.e-10
        row(T,ratio,bound,T*T/12)
