"""Agent B: local scan of the dual certificate around A's (w,g)=(8,16.052)."""
from dual_b import bound, kc, mp
for w,g in [(8,"15.9"),(8,"16.2"),(6,"16.052"),(10,"16.052")]:
    r=bound(mp.mpf(w),mp.mpf(g)); print(f"w={w}, g={g}: rho >= {mp.nstr(r,10)}, causal >= {mp.nstr(kc(r),9)} M_P", flush=True)
