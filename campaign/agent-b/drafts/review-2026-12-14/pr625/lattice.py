# B check: lattice completions of one shared dispersion, with umklapp (momenta mod 2 pi).
import numpy as np
rng=np.random.default_rng(3); N=400000; m=0.05
def w(P): return 2*np.sqrt((np.sin(P/2)**2).sum(-1))       # nearest-neighbor lattice, a=1
models={
 "continuous time, E=sqrt(m^2+w^2)": lambda P,mm: np.sqrt(mm*mm+w(P)**2),
 "Euclidean isotropic lattice, E=2 asinh(sqrt(m^2+w^2)/2)": lambda P,mm: 2*np.arcsinh(np.sqrt(mm*mm+w(P)**2)/2),
 "leapfrog real time tau=0.5, E=(2/tau) asin(tau sqrt(m^2+w^2)/2)": lambda P,mm: 4*np.arcsin(0.25*np.sqrt(mm*mm+w(P)**2)),
}
print("w(p)/p along axis, face and body diagonals at |p|=1,2,3 (a=1):")
for d in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.array([1,1,1])/np.sqrt(3)]:
    print("  ",[round(float(w(r*d)/r),4) for r in (1,2,3)])
for name,E in models.items():
    k=rng.uniform(-np.pi,np.pi,(N,3)); q=rng.uniform(-np.pi,np.pi,(N,3)); r=k-q   # umklapp automatic by periodicity
    conv=(E(k,0)-E(q,m)-E(r,m)).max(); split=(E(k,0)-E(q,0)-E(r,0)).max()
    p=rng.uniform(-np.pi,np.pi,(N,3)); s=rng.uniform(-np.pi,np.pi,(N,3)); ch=(E(p,m)-E(p-s,m)-E(s,0)).max()
    print(f"{name}\n   max excess: conversion {conv:.2e}, splitting {split:.2e}, Cherenkov {ch:.2e}")
print("Leapfrog energy-umklapp check: max E(tau=0.5) =",round(float(4*np.arcsin(0.25*np.sqrt(m*m+12))),4)," vs pi/tau =",round(2*np.pi,4)," (two maxima < 2 pi/tau, so no energy umklapp)")
print("Small-p photon velocity, Euclidean lattice along axis: v = 1 - p^2/4 + ... (v at p=0.1):",
      round(float((2*np.arcsinh(np.sin(0.1001/2))-2*np.arcsinh(np.sin(0.0999/2)))/0.0002),8))
