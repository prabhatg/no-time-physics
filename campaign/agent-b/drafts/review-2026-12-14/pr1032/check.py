# Agent B check of LAW-0485 (#1032). hbar = 1.
import numpy as np
from scipy.linalg import expm, eigh
from scipy.optimize import minimize
def kraw(D,lam=1.0):
    j=D/2; m=np.arange(-j,j)  # couplings of spin-j J_x in |j,m> basis
    c=lam*np.sqrt(j*(j+1)-m*(m+1))
    return np.diag(c,1)+np.diag(c,-1)
print("1. Spin-rotation (Krawtchouk) chain: W*T/(pi*D) at perfect transfer")
for D in (1,2,3,5,8):
    H=kraw(D); e=eigh(H,eigvals_only=True); W=e.max()-e.min(); T=np.pi/2
    amp=abs(expm(-1j*H*T)[D,0]); print(f"  D={D}: |amp|={amp:.12f}, WT/(pi D)={W*T/(np.pi*D):.6f}")
print("2. Can any path Hamiltonian beat it? best transfer probability at WT = 0.9 pi D (random restarts)")
rng=np.random.default_rng(3)
for D in (2,3):
    n=D+1
    def neg(x):
        H=np.diag(x[:n])+np.diag(x[n:],1)+np.diag(x[n:],-1)
        e=eigh(H,eigvals_only=True); W=e.max()-e.min()
        T=0.9*np.pi*D/W
        return -abs(expm(-1j*H*T)[D,0])**2
    best=min(minimize(neg,rng.normal(size=2*n-1),method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-9,'fatol':1e-12}).fun for _ in range(40))
    print(f"  D={D}: max P = {-best:.6f} (< 1 means the bound holds here)")
print("3. Uniform chain (coupling J=1, W=4): front moves at W/2, so WT/D -> 2")
N=401; H=np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
e,V=eigh(H)
for D in (50,100,150):
    ts=np.linspace(0.3*D,1.2*D,900)
    amps=[abs((V[D,:]*np.exp(-1j*e*t))@V[0,:]) for t in ts]
    tpk=ts[int(np.argmax(amps))]; print(f"  D={D}: first peak at WT/D = {4*tpk/D:.3f}, P = {max(amps)**2:.4f}")
print("4. Optimal covariant phase estimate with M+1 levels: max <cos> = cos(pi/(M+2))")
for M in (1,2,3,4): print(f"  M={M}: {np.cos(np.pi/(M+2)):.4f}")
