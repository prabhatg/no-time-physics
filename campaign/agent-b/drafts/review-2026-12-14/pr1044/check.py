# Agent B check of LAW-0490 to LAW-0494 (#1040-#1044)
import numpy as np
rng=np.random.default_rng(11)
# LAW-0491: smooth B0 mixing fraction chi_d = x^2/(2(1+x^2)), x = dm/Gamma ~ 0.770 (PDG)
x=0.770; print("LAW-0491 chi_d (x=0.770):",round(x*x/(2*(1+x*x)),4),"; CLEO .198 +- .019")
# LAW-0493: open/close cycle, output at contact 2k-1 (early) or 2k (late) with a fair coin -> gap correlation
L=rng.integers(0,2,size=2_000_00); pos=2*np.arange(L.size)+1+L; g=np.diff(pos)
c=np.corrcoef(g[:-1],g[1:])[0,1]; print("LAW-0493 lag-1 gap correlation (sim):",round(c,4),"(exact -1/2); mean gap",g.mean())
n=np.arange(1,2001); cnt=np.searchsorted(pos,n,side='right'); print("  max |count - n/2| over first 2000 contacts:",np.abs(cnt-n/2).max())
# LAW-0494: zero frame dragging against Gravity Probe B (37.2 +- 7.2 mas/yr)
print("LAW-0494 GP-B frame dragging z:",round(37.2/7.2,2))
# LAW-0494 coherence-loss identity at small theta: 2N(1-1/B)(1-cos theta) ~ N(1-1/B) theta^2
for B in (1.0,1+1e-9,1.001): print(f"  B={B}: per-step loss factor 2(1-1/B) = {2*(1-1/B):.3e}")
