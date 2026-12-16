"""Agent B: is A's choice g=16.052, w=8 the best dual certificate? The weak-duality bound holds for every (w>=0, g),
so scan g at w=8 and w at the best g. A larger lower bound on rho would raise the causal floor."""
import sys
from dual_b import bound, kc, mp
for w,g in [(8,15),(8,17),(8,18),(8,20),(8,"15.9"),(8,"16.2"),(6,"16.052"),(10,"16.052")]:
    r=bound(mp.mpf(w),mp.mpf(g)); print(f"w={w}, g={g}: rho >= {mp.nstr(r,10)}, causal >= {mp.nstr(kc(r),9)} M_P", flush=True)
