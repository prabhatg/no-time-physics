"""Agent B replay of LAW-0428 (#909). Own code: 12 sources on a ring, each linked to receiver i (bit 0) or i+1 (bit 1);
spinless fermions hop with amplitude J on active links only; equal site energies (m = 0). Exact fixed-particle-number ensemble."""
import numpy as np, mpmath as mp
from itertools import product
mp.mp.dps=60
N=12; beta=mp.mpf(20)               # k_B T = J/20
def levels(bits):
    deg=[0]*N
    for i,b in enumerate(bits): deg[(i+b)%N]+=1
    lv=[]
    for n in deg:                     # receiver with n inputs: star graph, levels +-sqrt(n), n-1 zeros; empty receiver: one zero
        lv+= [mp.sqrt(n),-mp.sqrt(n)]+[0]*(n-1) if n else [0]
    assert len(lv)==2*N
    return lv,deg
def esym(xs,K):                       # elementary symmetric polynomial e_K
    e=[mp.mpf(1)]+[mp.mpf(0)]*K
    for x in xs:
        for k in range(K,0,-1): e[k]+=e[k-1]*x
    return e[K]
# zero-temperature energies (first pair of defects)
def ground(bits,K): return sum(sorted(levels(bits)[0])[:K])
bal=[1]*N; pair=[1]*N; pair[3]=0      # one switch flipped: one double input, one empty receiver
for K in (12,11):
    print("== E(pair) - E(balanced), %d fermions: %s J"%(K,mp.nstr(ground(pair,K)-ground(bal,K),9)))
print("   closed forms 2-sqrt2 = %.6f, 1-sqrt2 = %.6f"%(2-2**.5,1-2**.5))
# thermal, pin switch 0 to bit 1; switches are equilibrated with the fermions at fixed number K
cache={}
for K in (12,11,6):
    Z=mp.mpf(0); f5=mp.mpf(0); f6=mp.mpf(0)
    for rest in product((0,1),repeat=N-1):
        bits=(1,)+rest
        key=tuple(sorted(levels(bits)[1]))
        if (key,K) not in cache: cache[(key,K)]=esym([mp.e**(-beta*x) for x in levels(bits)[0]],K)
        w=cache[(key,K)]; Z+=w
        if bits[5]==1: f5+=w
        if bits[6]==1: f6+=w
    print("== %d fermions: switch 5 follows the pin %.2f%%, switch 6 %.2f%%"%(K,100*f5/Z,100*f6/Z))
# rearrangement bound
phi=(1+5**.5)/2
lam=(2/3)*np.arcsinh(3/(4*phi))
print("== exposure bound N/(2 phi) at N=12: %.4f; analytic silent-repair ceiling exp(-lambda N) at kappa/g=1: %.4f%%"%(12/(2*phi),100*np.exp(-lam*12)))
print("   (A's 1.8264% is a sharper integer-certified bound with the first switch pinned; not replayed here)")
