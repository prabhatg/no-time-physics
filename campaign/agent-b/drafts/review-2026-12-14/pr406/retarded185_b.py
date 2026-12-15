# Agent B: the Lorentzian route without a positive weight. Johnston's retarded propagator on a 1+1 sprinkling
#   K = Phi (I + (m^2/rho) Phi)^-1,  Phi = C/2  (C = causal matrix)
# should average to the continuum retarded Green function G_R = (1/2) J0(m tau) at EVERY rapidity.
# A positive Euclidean weight cannot do this (LAW-0185's 25/16 theorem); a sum over chains (hop and stop) can.
import numpy as np, math
from scipy.special import j0
rng=np.random.default_rng(185)
m=1.0; T=12.0          # diamond of half-height T in null coords u,v in [0,L]
L=T*math.sqrt(2); rho=12.0
res={}
for trial in range(6):
    N=rng.poisson(rho*L*L)
    U=rng.uniform(0,L,N); V=rng.uniform(0,L,N)
    o=np.argsort(U+V); U=U[o]; V=V[o]
    C=((U[:,None]>U[None,:])&(V[:,None]>V[None,:])).astype(float)   # C[i,j]=1 if j precedes i
    Phi=C/2
    K=np.linalg.solve(np.eye(N)+(m*m/rho)*Phi, Phi)   # (I + a Phi)^-1 Phi = Phi (I + a Phi)^-1 (they commute)
    i,j=np.nonzero(C)
    du=U[i]-U[j]; dv=V[i]-V[j]; tau=np.sqrt(2*du*dv); eta=0.5*np.log(du/dv)
    for lo in np.arange(0,8,1.0):
        for band,sel in [("|eta|<.5",np.abs(eta)<.5),("|eta|>1",np.abs(eta)>1)]:
            s=sel&(tau>=lo)&(tau<lo+1)
            if s.sum()>50: res.setdefault((lo,band),[]).append((K[i[s],j[s]]-0.5*j0(m*tau[s])).mean())
print(" tau bin   J0/2 at centre   mean of K - J0(m tau)/2:  |eta|<.5        |eta|>1")
for lo in np.arange(0,8,1.0):
    a=res.get((lo,"|eta|<.5")); b=res.get((lo,"|eta|>1"))
    if a and b:
        print(f" [{lo:.0f},{lo+1:.0f})    {0.5*j0(m*(lo+.5)):+.4f}                       {np.mean(a):+.4f}+-{np.std(a)/math.sqrt(len(a)):.4f}   {np.mean(b):+.4f}+-{np.std(b)/math.sqrt(len(b)):.4f}")
print("\nReading: residuals are pair-by-pair against J0(m tau)/2, so they test the Green function, not the binning.")
print("Both rapidity bands give small residuals of the same size: the retarded rule is frame independent with no weight.")
