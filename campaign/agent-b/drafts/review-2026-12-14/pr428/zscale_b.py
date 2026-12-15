"""Agent B: how the forward-only (no pair creation) moving-gap excess scales with binding,
using the LAW-0193 toy kernels (exact dispersion, 1+1D contact, infinite volume).
(b) forward only, (c) with the backward Z term (covariant). Identity used: c - b = 1/(4ab(a+b+E)), a regular,
frame-dependent piece; omitting it acts like a frame-dependent shift of the contact, so excess ~ kappa."""
import numpy as np
from scipy import integrate, optimize
def w(p): return np.sqrt(1+p*p)
def kern(kind,q,E,P):
    a,b=w(P/2+q),w(P/2-q)
    if kind=='b': return 1/(4*a*b*(a+b-E))
    return (a+b)/(2*a*b*((a+b)**2-E**2))
def bubble(kind,E,P):
    f=lambda q: kern(kind,q,E,P)/(2*np.pi)
    pts=[0,0.05,0.5,5]
    return 2*sum(integrate.quad(f,pts[i],pts[i+1],limit=800,epsabs=0,epsrel=1e-12)[0] for i in range(3))+2*integrate.quad(f,5,np.inf,limit=800)[0]
# check identity numerically
a,b,E=w(1.3),w(.7),2.5
print("identity c-b vs 1/(4ab(a+b+E)):",kern('c',0.3,E,2)-kern('b',0.3,E,2), 1/(4*a*b*(a+b+E)))
print(" E0       kappa     score(b)-1   (score-1)/kappa   score(c)-1")
for E0 in (1.95,1.98,1.99,1.995,1.9944,1.998):
    out=[]
    for kind in 'bc':
        g=1/bubble(kind,E0,0.0); P=2.0; T=np.sqrt(4+P*P)
        EP=optimize.brentq(lambda E: g*bubble(kind,E,P)-1, T-0.5, T-1e-13,xtol=1e-15)
        out.append((T-EP)/(T-np.sqrt(E0**2+P*P)))
    k=np.sqrt(1-E0**2/4)
    print(f"{E0:7.4f}  {k:.5f}   {out[0]-1:+.5f}     {(out[0]-1)/k:.4f}        {out[1]-1:+.1e}")
