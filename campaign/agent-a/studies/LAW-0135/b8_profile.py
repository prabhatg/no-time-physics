# Agent B: generalize the clock split to an arbitrary smooth profile D(s).
# Claim: for large n, w_y,n^2 - w_z,n^2 -> (1/L) int_0^L V ds, V = (lnD)'^2/4 - (lnD)''/2   (from sqrt(w)=D^-1/2)
import numpy as np
from scipy.linalg import eigh_tridiagonal
L=1.0; N=6000; s=np.linspace(0,L,N+1); hs=L/N
def modes(w,k=12):
    # -(w u')' = lam w u, Dirichlet; finite differences on interior points (symmetric generalized -> scale)
    wm=w(0.5*(s[1:]+s[:-1]))           # midpoints
    wi=w(s[1:-1])
    d=(wm[:-1]+wm[1:])/hs**2; e=-wm[1:-1]/hs**2
    # symmetrize: D^{-1/2} A D^{-1/2}
    d2=d/wi; e2=e/np.sqrt(wi[:-1]*wi[1:])
    return eigh_tridiagonal(d2,e2,select='i',select_range=(0,k-1))[0]
for name,D,lnDp,lnDpp in [
  ("sine", lambda x:1.5625*(1+0.3*np.sin(2*np.pi*x)), None,None),
  ("gauss",lambda x:1+0.8*np.exp(-((x-0.4)/0.15)**2),None,None)]:
    wz=lambda x: np.ones_like(x); wy=lambda x: 1/D(x)
    lz=modes(wz); ly=modes(wy)
    xx=np.linspace(0,L,200001); lnD=np.log(D(xx)); d1=np.gradient(lnD,xx); d2=np.gradient(d1,xx)
    V=d1**2/4-d2/2; pred=np.trapezoid(V,xx)/L
    print(name,"diff of squared freqs n=1..12:",np.round(ly-lz,4)," predicted large-n limit",round(pred,4))
