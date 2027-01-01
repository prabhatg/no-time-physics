# Agent B check of LAW-0513 (#1094): six exponential channels, log-averaged calibration
from mpmath import mp, digamma, polygamma, log, exp, sqrt
mp.dps=20; k=6; c=2.5/log(10)
ElnG=digamma(k)-log(k)            # mean log of a mean-one gamma(k) gain
varlnG=polygamma(1,k)
print(f"1. E ln G = {float(ElnG):.6f}; H_log/H* = exp(-E ln G / 2) = {float(exp(-ElnG/2)):.6f} (A: 1.04375); needed 72.30/69.52 = {72.30/69.52:.5f}")
print(f"2. extra scatter SD = {float(c*sqrt(varlnG)):.5f} mag (A: .46233) vs 70 LMC Cepheids .08597 mag: {float(c*sqrt(varlnG))/0.08597:.1f} times")
print(f"3. A's bound: ln(H_log/H*) = {float(-ElnG/2):.5f} <= (5/12) Var ln G = {float(5*varlnG/12):.5f}")
# 4. the five-to-one cold/baryon split against Planck 2018 abstract values
oc,soc,ob,sob=0.120,0.001,0.0224,0.0001
r=oc/ob; sr=r*((soc/oc)**2+(sob/ob)**2)**0.5
print(f"4. Planck 2018 Omega_c h^2 / Omega_b h^2 = {r:.3f} +- {sr:.3f}; the model's 5 is {(r-5)/sr:.1f} SE low (abstract-level values)")
