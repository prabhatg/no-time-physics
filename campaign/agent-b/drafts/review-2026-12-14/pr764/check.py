# Agent B independent checks for LAW-0361 (#764)
import numpy as np, mpmath as mp
rng=np.random.default_rng(361)
print("1. Overlap of two equal causal diamonds with common centre and relative rapidity eta")
def frac(eta,dim,M=4_000_000):
    t=rng.uniform(-1,1,M); x=rng.uniform(-1,1,(M,dim-1))
    r=np.linalg.norm(x,axis=1); inA=(np.abs(t)+r<=1)
    ch,sh=np.cosh(eta),np.sinh(eta)
    tp=ch*t-sh*x[:,0]; xp=x.copy(); xp[:,0]=ch*x[:,0]-sh*t
    inB=(np.abs(tp)+np.linalg.norm(xp,axis=1)<=1)
    return (inA&inB).sum()/inA.sum()
for dim in (2,4):
    for eta in (np.log(2),1.0):
        print("  d=%d eta=%.4f  Monte Carlo %.4f  e^-eta %.4f"%(dim,eta,frac(eta,dim),np.exp(-eta)))
print("  v = 0.6c has rapidity atanh(0.6) =",round(np.arctanh(0.6),6),"= ln 2 =",round(np.log(2),6))
print("2. g* from M: g* = 12 pi/(C M) at L = l")
Mlo,Mhi=6.830807869,6.831372182
for name,C in (("SM, xi=0",1),("SM+3, xi=0",4),("MSSM, xi=0",111),("MSSM, xi=1/6",13)):
    g=(12*np.pi/(C*Mhi),12*np.pi/(C*Mlo)); print("  %-13s C=%3d  g* in [%.6f, %.6f]  l/l_P in [%.5f, %.5f]"%(name,C,g[0],g[1],1/np.sqrt(g[1]),1/np.sqrt(g[0])))
print("  L -> 2L multiplies g* by",(2)**2)
print("3. Jensen screen a*zeta(2) <= M with a = 4/sqrt6:",round(4/np.sqrt(6)*np.pi**2/6,6),"<=",Mlo)
print("4. Kallen-Lehmann: a positive spectral measure gives D(k^2) = int rho(s)ds/(k^2+s) >= rho-weight/k^2 asymptotically,")
print("   so a propagator falling faster than 1/k^2 (as 1/F with F saturating gives a contact, not decay) cannot be positive:")
z=np.logspace(0,6,7); s=np.array([0.0,1,4,9]); w=np.array([1,.5,.3,.2])
D=(w[None,:]/(z[:,None]+s[None,:])).sum(1); print("   z*D(z) for a positive spectrum tends to total weight",w.sum(),":",np.round(z*D,4)[-3:])
print("5. The order's own curvature coupling: B -> box - R/2 means xi = 1/2, so each real scalar has C = 1 - 6(1/2) = -2")
for name,ns,nw,nv in (("SM",4,45,12),("SM+3",4,48,12),("MSSM",98,61,12)):
    print("  %-5s C(xi=1/2) = %d"%(name,ns*(-2)+nw*1+nv*(-4)))
