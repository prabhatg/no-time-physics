# B check for LAW-0292: photon decay with the quartic repair, species-specific versus universal.
import numpy as np, mpmath as mp
rng=np.random.default_rng(1)
L=1.0
def E(p,m,eta): return np.sqrt(m*m+p*p-eta*p**4/L**2)
print("1. Collinear photon conversion threshold, electron has -p^4/L^2, photon exact (eta_g=0):")
x=mp.mpf(1)/2-mp.sqrt(3)/6
print("   optimal split x =",mp.nstr(x,8)," K^4 = 12 m^2 L^2, K/sqrt(mL) =",mp.nstr(mp.mpf(12)**0.25,8))
m=1e-3
def excess(k,m,eg,ee,n=4000):
    x=np.linspace(1e-4,1-1e-4,n); return (E(k,0,eg)-(E(x*k,m,ee)+E((1-x)*k,m,ee))).max()
K=12**0.25*np.sqrt(m*L)
print("   numeric: excess at 0.99K =",f"{excess(0.99*K,m,0,1):.2e}"," at 1.01K =",f"{excess(1.01*K,m,0,1):.2e}")
print("2. Universal quartic: photon and electron share eta=1 (same dispersion function, masses differ).")
worst={"gamma->ee":-1,"e->e gamma (Cherenkov)":-1,"gamma->gamma gamma":-1}
for _ in range(400000):
    # random 3D configurations inside the effective domain p < 0.4 L
    k=rng.uniform(0,0.4); q=rng.uniform(0,k); c=rng.uniform(-1,1)
    # gamma(k) -> e(q,dir) + e(k-q vector)
    p2=np.sqrt(max(k*k+q*q-2*k*q*c,0))
    if p2<0.4:
        worst["gamma->ee"]=max(worst["gamma->ee"],(E(k,0,1)-E(q,m,1)-E(p2,m,1))/k)
        worst["gamma->gamma gamma"]=max(worst["gamma->gamma gamma"],(E(k,0,1)-E(q,0,1)-E(p2,0,1))/k)
    p=rng.uniform(0,0.4); qq=rng.uniform(0,p); pf=np.sqrt(max(p*p+qq*qq-2*p*qq*c,0))
    if pf<0.4: worst["e->e gamma (Cherenkov)"]=max(worst["e->e gamma (Cherenkov)"],(E(p,m,1)-E(pf,m,1)-E(qq,0,1))/max(p,1e-9))
for kk,v in worst.items(): print(f"   {kk:26s} max normalized excess {v:.3e} ({'closed' if v<=1e-12 else 'OPEN'})")
print("3. Universal quartic with the other sign (+p^4), same test:")
worst2={}
for name in ["gamma->ee","e->e gamma","gamma->gamma gamma"]: worst2[name]=-1
for _ in range(400000):
    k=rng.uniform(0,0.4); q=rng.uniform(0,k); c=rng.uniform(-1,1); p2=np.sqrt(max(k*k+q*q-2*k*q*c,0))
    worst2["gamma->ee"]=max(worst2["gamma->ee"],(E(k,0,-1)-E(q,m,-1)-E(p2,m,-1))/k)
    worst2["gamma->gamma gamma"]=max(worst2["gamma->gamma gamma"],(E(k,0,-1)-E(q,0,-1)-E(p2,0,-1))/k)
    p=rng.uniform(0,0.4); qq=rng.uniform(0,p); pf=np.sqrt(max(p*p+qq*qq-2*p*qq*c,0))
    worst2["e->e gamma"]=max(worst2["e->e gamma"],(E(p,m,-1)-E(pf,m,-1)-E(qq,0,-1))/max(p,1e-9))
for kk,v in worst2.items(): print(f"   {kk:26s} max normalized excess {v:.3e} ({'closed' if v<=1e-12 else 'OPEN'})")
print("4. Observational floor for the species-specific quartic (electron, m=0.511 MeV):")
me=0.511e6
for Kg,name in [(1.4e15,"LHAASO 1.4 PeV photon"),(1.0e14,"100 TeV photon")]:
    Lmin=Kg**2/(np.sqrt(12)*me); print(f"   {name}: Lambda > {Lmin:.2e} eV = {Lmin/1e9:.2e} GeV = {Lmin/1.22e28:.1e} Planck masses")
print("5. Orientation splitting 80/2673 v^2 at Earth's speed in the CMB frame (v = 369.8 km/s):")
v=369.8/299792.458; s=80/2673*v*v; print(f"   v/c = {v:.4e}, splitting = {s:.2e}; ion-clock anisotropy tests reach about 1e-18, ratio {s/1e-18:.1e}")
print("6. Hydrogen check: gap(1s-2p) * a0 = (3/8) alpha^2 m * 1/(alpha m) = 3 alpha/8:", mp.nstr(mp.mpf(3)/8/137.035999,6))
print("7. 1/H for H=9/11 is",11/9," not the reported pair redshift 10/9; B's #622 stocktake line equating them was wrong.")
