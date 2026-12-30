# Agent B check of LAW-0497 (#1049)
import numpy as np
from scipy.linalg import expm
hbar=1.0; J=0.7; a=1.3
mstar=hbar**2/(2*J*a*a)   # curvature of E(k) = -2J cos(ka) at k=0
print("hbar/J =",hbar/J,"; 2 m* a^2/hbar =",2*mstar*a*a/hbar)
# mean arrival time per added site in a uniform chain with an absorbing end leak 2J/hbar (Kropf et al. Eq. 9 form)
def mean_arrival(N):
    H=-J*(np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)).astype(complex)
    H[N-1,N-1]+=-1j*(2*J/hbar)/2*hbar   # leak rate kappa = 2J/hbar on last site
    psi0=np.zeros(N,complex); psi0[0]=1
    ts=np.linspace(0,80*N/J,40000); dt=ts[1]-ts[0]
    w,V=np.linalg.eig(H); c=np.linalg.solve(V,psi0)
    amp=(V[N-1,:]*c)[None,:]*np.exp(-1j*np.outer(ts,w))
    pN=np.abs(amp.sum(1))**2; rate=(2*J/hbar)*pN
    return (ts*rate).sum()*dt, rate.sum()*dt
prev=None
for N in (4,8,12,16):
    t,P=mean_arrival(N); print(f"N={N}: arrival prob {P:.4f}, mean arrival {t:.4f}" + (f", per site {(t-prev)/4:.4f} (hbar/J = {hbar/J:.4f})" if prev is not None else "")); prev=t
