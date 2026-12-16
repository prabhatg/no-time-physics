"""Agent B: w scan at the improved g=15.827717, then re-optimize g at the best w."""
from dual_b import bound, kc, mp
from dualopt3_b import best_g
g0=mp.mpf('15.827717'); res=[]
for w in [6,7,9,10,12]:
    r=bound(mp.mpf(w),g0); res.append((r,w)); print(f"w={w}, g={g0}: rho >= {mp.nstr(r,10)}",flush=True)
r,w=max(res)
if r>mp.mpf('1.473910586'):
    g,r=best_g(mp.mpf(w),"15.5","16.0")
    print(f"w={w}: best g={mp.nstr(g,8)}, rho >= {mp.nstr(r,10)}, causal >= {mp.nstr(kc(r),9)} M_P",flush=True)
else: print("w=8 stays best among the scanned weights")
