"""Exploratory lifetime and conditional response of the two-pole transfer."""
import numpy as np
from math import pi,sqrt
from scipy.special import roots_legendre
from decay import M,v,q,p0,eta,solve,rates,dual
def secondary(k,n):
    m,R,U=solve(k);l,h=m
    assert h>3*l
    # final labelled l+,l+,l-; integrate s13 and cos in pair rest frame
    T=U.T@U
    C=q*p0*(-1/135-2/2025)
    contact=4*(.1*T[0,0]*T[0,1]+C*U[0,0]**3*U[0,1])
    prod=(v*eta)**2*U[0,0]**3*U[0,1]
    t,w=roots_legendre(n)
    s0=4*l*l;s1=(h-l)**2
    s=((s1+s0)+(s1-s0)*np.sin(t*pi/2))/2;ds=(s1-s0)*pi/4*np.cos(t*pi/2)
    half=.5*np.sqrt(((h+l)**2-s)*(s1-s)*(s-s0)/s)
    alt=(h*h+3*l*l-s[:,None])/2+half[:,None]*t
    amp=contact+prod*(1/(s[:,None]-M*M)+1/(alt-M*M))
    return contact,prod,((w*ds*half)@(amp**2)@w)/(512*pi**3*h**3)
def change(k):
    # derivative of pole product under population calibration, not a real-time drive
    D=.000331173701485
    K=np.array([[1.,-k],[-k,1+k*k]])
    def inv(x):
        L=np.array([[1+v*(1+x*D/p0),-1.],[-1.,1.]])
        return np.log(np.prod(np.linalg.eigvals(np.linalg.solve(K,L))))
    z=(inv(.001)-inv(-.001))/.002
    assert abs(z-D/p0)<1e-9
    return z
print('k contact product width H->lll lifetime ratio Hwidth/H poleProductDerivative')
for k in [0,.25,1,-.5,dual]:
    a,b,r=secondary(k,48)
    assert abs(r-secondary(k,96)[2])<1e-8*r and r>0
    print(*('%.9g'%x for x in (k,a,b,r,1/r,r/solve(k)[0][1],change(k))))
print('charged-mass split vs pole-only fit')
m,R,U=solve(.25)
m2,R2,U2=solve(dual)
assert max(abs(m-m2))<1e-12
# derivative-match rival: independent Hermitian quadratic coupling to X
old=v*eta*np.diag([1.,0.]);s=np.linalg.inv(U)
C=s.T@(U2.T@old@U2)@s
print('X coupling matrix C11 C12 C22',*('%.10g'%t for t in (C[0,0],C[0,1],C[1,1])))
assert max(abs((U.T@C@U-U2.T@old@U2).ravel()))<1e-12
