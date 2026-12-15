"""Agent B. Separable class on W=16,L=64: smallest charged group speed compatible with c_IR=1.
f(p)=(1/a^2) sum_{k<=K} c_k (1-cos k t), unit low-energy matter speed (sum c_k k^2=2), f>=0.
Minimise max 3D group speed subject to c_IR=1 (numerical, not certified)."""
import numpy as np
from scipy.optimize import minimize
from conelib import rounded, speeds
W,L=16,64; a=2*np.pi/W; t=2*np.pi*np.arange(L)/L
def fam(c):
    k=np.arange(1,len(c)+1)
    c=c.copy(); c[0]+= (2-np.dot(c,k**2))   # enforce sum c_k k^2 = 2 via k=1 term
    f=(c[:,None]*(1-np.cos(np.outer(k,t)))).sum(0)/a**2
    d=(c[:,None]*k[:,None]*np.sin(np.outer(k,t))).sum(0)/a
    return f,d,c
for K in [2,3,4,6,8]:
    # start: cosine fit of A's eta=3.019 stencil, and the elementary stencil
    fA,_=rounded(W,L,3.019)
    M=np.array([(1-np.cos(k*t)) for k in range(1,K+1)]).T/a**2
    starts=[np.linalg.lstsq(M,fA,rcond=None)[0], np.eye(K)[0]*2.0]
    best=None
    for s in starts:
        def obj(c):
            f,d,_=fam(c)
            if f.min()<-1e-9: return 1e3*(1-f.min())
            cI,v,va=speeds(f,d)
            if not np.isfinite(cI): return 1e3
            return v+400*(cI-1)**2
        r=minimize(obj,s,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-9,fatol=1e-12,adaptive=True))
        f,d,c=fam(r.x); cI,v,va=speeds(f,d)
        if best is None or (abs(cI-1)<.01 and v<best[1]) : best=(cI,v,va,c)
    cI,v,va,c=best
    print(f"K={K}: c_IR={cI:.4f}  min max|v|={v:.4f} (axial {va:.4f})  ratio v/c={v/cI:.4f}  c_k={np.round(c,4)}",flush=True)
