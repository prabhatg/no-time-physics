# Agent B independent toy: how a proton-energy-dependent proton loss shifts a fitted from the aSPECT integral spectrum
# Phase space only (no Fermi function, no radiative or recoil-order terms), neutron at rest, barriers 50-400 V.
import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(7); n=4_000_000
me,Mp,Delta=0.51099895,938.27209,1.29333236   # MeV
E0=Delta-me                                     # electron kinetic endpoint (recoil neglected)
Te=rng.uniform(0,E0,n); c=rng.uniform(-1,1,n)
Ee=Te+me; pe=np.sqrt(Ee**2-me**2); Enu=Delta-Ee; beta=pe/Ee
w0=pe*Ee*Enu**2                                  # phase space
Tp=(pe**2+Enu**2+2*pe*Enu*c)/(2*Mp)*1e6          # proton kinetic energy, eV
U=np.arange(50,401,25.0)
def spec(weight):  # integral spectra for the 1 and beta*cos parts
    N0=np.array([np.sum(weight*w0*(Tp>u)) for u in U]); N1=np.array([np.sum(weight*w0*beta*c*(Tp>u)) for u in U]); return N0,N1
ones=np.ones(n); A0,A1=spec(ones)
atrue=-0.10687
def fit(M):
    r=lambda p: (p[0]*(A0+p[1]*A1)-M)/np.sqrt(M)
    return least_squares(r,[1.0,atrue]).x[1]
print("barriers",U[0],"to",U[-1],"V; a_true",atrue,"; check no loss ->",round(fit(A0+atrue*A1),5))
Tmax=Tp.max(); print(f"max proton energy {Tmax:.1f} eV")
shapes={"flat":ones,"1/sqrt(T)":1/np.sqrt(np.maximum(Tp,1.0)),"proportional to T":Tp,"linear to zero at endpoint":np.clip(1-Tp/Tmax,0,None)}
pw=w0*(1+atrue*beta*c)
for name,f in shapes.items():
    eps=0.0116/np.average(f,weights=pw)          # mean loss 1.16 percent
    L=np.clip(1-eps*f,0,1); B0,B1=spec(L); a=fit(B0+atrue*B1)
    print(f"loss {name:28s}: fitted a {a:.5f}, shift {a-atrue:+.5f}")
print("observed aSPECT minus PERKEO-implied a: -0.10402 - (-0.10687) = +0.00285, aSPECT error 0.00082")
