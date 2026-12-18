# B check for LAW-0290 (report text only; no files on GitHub yet).
# Landau stability: a particle of dispersion E(k) cannot emit a neutral quantum of dispersion w(q)
# and stay in the same charge sector if E(k) - E(k-q) <= w(q) for all k,q.
import numpy as np
rng=np.random.default_rng(290)
def Elat(k,m): return np.sqrt(m**2+np.sum(2-2*np.cos(k),axis=-1))
def wlat(q): return np.sqrt(np.sum(2-2*np.cos(q),axis=-1))
def wrel(q):  # continuum speed-1 wave, minimal image of q on the torus
    q=(q+np.pi)%(2*np.pi)-np.pi; return np.linalg.norm(q,axis=-1)
N=2_000_000
for m in (0.0,0.5,1.0,2.0):
    k=rng.uniform(-np.pi,np.pi,(N,3)); q=rng.uniform(-np.pi,np.pi,(N,3))
    d=Elat(k,m)-Elat(k-q,m)
    print("m=%.1f  max[E(k)-E(k-q)-w_lat(q)] = %+.3e   max[...-w_rel(q)] = %+.3e"
          %(m,(d-wlat(q)).max(),(d-wrel(q)).max()))
# heavier species decaying to a lighter one plus a wave: allowed whenever M>m (k=q=0 gives M-m>0)
print("heavier-to-lighter at rest: E_M(0)-E_m(0)-w(0) =",2.0-1.0-0.0,"> 0, so only a conserved label can forbid it")
