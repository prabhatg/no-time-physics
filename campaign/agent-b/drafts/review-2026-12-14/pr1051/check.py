# Agent B check of LAW-0498 (#1051): relative-phase information with a finite energy reference
import numpy as np
from math import comb
def qfi(rho_fn,phi=0.3,h=1e-5):
    # symmetric logarithmic derivative QFI via eigen decomposition
    r=rho_fn(phi); dr=(rho_fn(phi+h)-rho_fn(phi-h))/(2*h)
    w,V=np.linalg.eigh(r); d=V.conj().T@dr@V; F=0
    for i in range(len(w)):
        for j in range(len(w)):
            if w[i]+w[j]>1e-12: F+=2*abs(d[i,j])**2/(w[i]+w[j])
    return F.real
def twirled(sys_E, ref_E, ref_amp, phi):
    # system qubit (|0>+e^{i phi}|1>)/sqrt2 with energies sys_E; reference pure state; dephase in total energy
    s=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
    psi=np.kron(s,ref_amp); E=np.add.outer(sys_E,ref_E).ravel()
    rho=np.outer(psi,psi.conj())
    mask=np.isclose(E[:,None],E[None,:])
    return rho*mask
D=1.0
n=4; b=np.array([comb(n,k) for k in range(n+1)])/2**n
refE=np.arange(n+1)*D; var=(b*refE**2).sum()-(b*refE).sum()**2
F1=qfi(lambda p: twirled(np.array([0,D]),refE,np.sqrt(b),p))
print(f"binomial reference n=4, spacing D: variance {var:.3f} D^2, relative-phase Fisher {F1:.4f} (bound 4 var/(4 var + D^2) = {4*var/(4*var+D*D):.4f})")
ref2E=np.array([-D,D])+2*D; F2=qfi(lambda p: twirled(np.array([0,D]),ref2E,np.array([1,1])/np.sqrt(2),p))
print(f"two-level reference at mean +- D (gap 2D): variance {D*D:.3f} D^2, relative-phase Fisher {F2:.4f}")
print("unrestricted (no reference) Fisher for c=1:",1.0)
# A's request: try to break the bound with holes, degenerate levels and offset ladders
rng=np.random.default_rng(2); worst=-1; eq=0
for trial in range(3000):
    kind=trial%3
    if kind==0: E=np.arange(6)*D                      # ladder
    elif kind==1: E=np.sort(rng.choice(np.arange(8),size=5,replace=False))*D  # holes
    else: E=np.concatenate([np.arange(3)*D, np.arange(3)*D+0.37*D])           # two offset ladders (degenerate gaps)
    amp=np.abs(rng.normal(size=E.size)); amp/=np.linalg.norm(amp)
    p=amp**2; var=(p*E**2).sum()-(p*E).sum()**2
    F=qfi(lambda ph: twirled(np.array([0,D]),E,amp,ph)); bound=4*var/(4*var+D*D)
    worst=max(worst,F-bound); eq+= abs(F-bound)<1e-6
print(f"3000 random references (ladders, holes, two offset ladders): max(F - bound) = {worst:.2e}; equality cases {eq}")
