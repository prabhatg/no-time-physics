# Agent B check of LAW-0512 (#1092)
from statistics import NormalDist
N=NormalDist()
p1,p2=.74113385,.73937783; d=p1-p2
za=N.inv_cdf(1-.025/12/2); zb=N.inv_cdf(.9)
n=(za+zb)**2*(p1*(1-p1)+p2*(1-p2))/d**2
print(f"1. order contrast {d:.8f}; z_alpha {za:.4f} (A: 3.0781); preparations per order {n:,.0f} (A: 2,370,282)")
base=73.50; drops={"no Cepheids":72.51,"no SNe Ia":73.43,"no TRGB/SBF":73.53}
need=72.30-69.52
for k,v in drops.items(): print(f"2. drop-one {k}: shift {abs(base-v):.2f} km/s/Mpc")
print(f"   needed ladder minus sound-horizon-free (adjusted) {need:.2f}; largest single-rung shift {max(abs(base-v) for v in drops.values()):.2f} -> Gate 1 passes, shared calibration still open")
print("3. 0512's regeneration model: a fixed integrated rate with commuting generators carries no order information and no absolute expansion scale -> fails Gate 2 (A's own finding)")
