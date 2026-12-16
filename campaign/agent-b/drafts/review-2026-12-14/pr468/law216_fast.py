"""Agent B, LAW-0216 review, part 2 (SciPy): density-threshold table and intermediate-probe amplitudes."""
import numpy as np
from scipy import integrate, special, optimize
k=np.sqrt(2*np.pi/3)
def b(z): return np.where(z>0, z*special.k1(np.maximum(z,1e-300)), 1.0)   # E_Y exp(-s/Y)=b(2 sqrt s)
def loss(x):
    f=lambda u,al: float((1-2*b(2*np.sqrt(x*al*u/k))+b(2*np.sqrt(2*x*al*u/k)))*(2*al/(15/16))*2*np.exp(-u*u)/np.sqrt(np.pi))
    return integrate.dblquad(f,0.25,1,0,9,epsabs=1e-13,epsrel=1e-11)[0]
for d in [.1,.01,.001]:
    x=optimize.brentq(lambda x: loss(x)-d, d/0.40, d/0.25, xtol=1e-14)
    print(f"loss {d}: x = {x:.8f}, n/Q^2 = 16/x^2 = {16/x**2:.6g}")
h=lambda s: special.j1(np.sqrt(s))/np.sqrt(s) if s>1e-14 else 0.5
S=lambda v: np.sinc(v)       # numpy sinc(v)=sin(pi v)/(pi v)
def amp(q):
    mixed=-4*integrate.quad(lambda u: u*h(1-2*u)*S(2*q*u),0,.5,epsabs=1e-13)[0]
    inner=4*integrate.dblquad(lambda s,u: s*s*h(u*u-s*s)*h((1-u)**2-s*s)*S(2*q*s),0,.5,0,lambda u:u,epsabs=1e-14)[0]
    return S(q)+mixed+inner
A0=amp(0)
print(f"A[1]/N = {A0:.12f}   J0(1) = {special.j0(1):.12f}   lower bound 143/192 = {143/192:.6f}")
for q in [0.95,1,1.05,2]: print(f"q={q}: normalized amplitude {amp(q)/A0:.9f}")
print(f"bound 49/143 = {49/143:.6f}  (1/4+1/192 = 49/192)")
