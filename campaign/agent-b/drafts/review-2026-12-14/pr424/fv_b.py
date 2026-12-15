"""Agent B: what is the covariant moving-gap target in a FINITE box?
Covariant contact (treatment c of #423: both orderings, relativistic legs) on a periodic ring of length L=2*pi*k,
exact lines w(p)=sqrt(1+p^2), momenta j/k, total P=0 and P=2.  Score as in LAW-0193/0194:
   score = [T(P)-E(P)] / [sqrt(T0^2+P^2) - sqrt(E0^2+P^2)],  T0 = 2.
Prediction (Rummukainen-Gottlieb moving-frame finite volume): when the bound state is box-sized (weak coupling),
the invariant-mass shift in the moving frame is the rest shift divided by gamma, so score -> 1/gamma = 1/sqrt(2).
When the state is localized (binding momentum kappa*L >> 1) the score -> 1."""
import numpy as np
from scipy.optimize import brentq
def kern(E,P,k,J=200000):
    j=np.arange(-J,J+1); q=j/k
    a=np.sqrt(1+(P/2+q)**2); b=np.sqrt(1+(P/2-q)**2); S=a+b
    return np.sum(S/(2*a*b*(S*S-E*E)))/(2*np.pi*k)
def E_of(g,P,k):
    T=2*np.sqrt(1+P*P/4)
    return brentq(lambda E: g*kern(E,P,k)-1, 0.0, T-1e-14, xtol=1e-15)
print(" k(L=2pi k)   g        E0          binding 2-E0   kappa*L    score")
for k in (2,8,32):
    L=2*np.pi*k
    for g in (1e-4,1e-2,0.3,1.0,3.0,8.0):
        E0=E_of(g,0,k); E2=E_of(g,2,k)
        T2=np.sqrt(8); D=T2-np.sqrt(E0**2+4)
        sc=(T2-E2)/D
        kap=np.sqrt(max(1-E0**2/4,0))
        print(f"{k:4d}  {g:9.1e}  {E0:.10f}  {2-E0:.3e}  {kap*L:8.3f}  {sc:.5f}")
print("1/sqrt(2) =",1/np.sqrt(2))
