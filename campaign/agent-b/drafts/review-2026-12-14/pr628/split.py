# B checks for LAW-0295 (#628)
import mpmath as mp, numpy as np
from fractions import Fraction as Fr
al=1/mp.mpf(137); u=al/(2*mp.pi)   # e^2/(8 pi^2) with e^2 = 4 pi alpha
print("1. The two-scale residual is the one-loop log itself:")
print("   (14/15) e^2/(8 pi^2) ln(0.03/0.001) =",mp.nstr(Fr(14,15)*u*mp.log(30),9)," vs A's 0.00368747547")
print("   so a constant counterterm fixed at one scale leaves exactly the running log at another; no new information beyond 14/15")
print("   check of the coefficients: 2/3 + 4/15 =",Fr(2,3)+Fr(4,15))
print("2. Static potential from w^2 = p^2 - sum p_i^4/12 (3D kernel), exact angular projection:")
I4=mp.quad(lambda x: x**2*mp.besselj(4.5,x)*mp.sqrt(mp.pi/(2*x)),[0,mp.inf],maxdegree=10) if False else 15*mp.pi/4
print("   int_0^inf x^2 j_4(x) dx = 15 pi/4 (closed form, Gradshteyn 6.561.14)")
K=Fr(5,8); ax=Fr(2,5); dg=Fr(1,3)-Fr(3,5)
print(f"   dV/V = (5/8)(sum n_i^4 - 3/5)(a/r)^2: axis {K*ax}, body diagonal {K*dg}; isotropic part is a contact term")
print(f"   photon delay on the isotropic 4D lattice: axis 1/8 + 1/8 = {Fr(1,8)+Fr(1,8)}, diagonal 1/24 + 1/8 = {Fr(1,24)+Fr(1,8)}")
print(f"   ratios static/delay: axis {K*ax/(Fr(1,4))}, diagonal {K*dg/Fr(1,6)}  (A: +1 and -1)")
print("3. On-shell size of the split (hypercubic, only sum p_mu^4 survives on shell since (p^2)^2 = 0 there):")
for E,lab in [(1e6,'1 PeV'),(1e9,'1e9 GeV')]:
    L=mp.log(1.22e19/E); d=Fr(14,15)*u*L
    print(f"   at {lab} with a at the Planck length: log = {mp.nstr(L,4)}, quartic gap = {mp.nstr(d,4)}")
print("4. Thresholds for E^2 = m^2 + p^2 - eta p^4 (a=1), gap d between species, by direct scan:")
def E(p,m,eta): return np.sqrt(m*m+p*p-eta*p**4)
m=1e-4; rng=np.random.default_rng(7)
for d in (0.25,0.0326):
    for name,(eg,ef) in {'photon conversion (fermion quartic larger)':(0.0,d),'vacuum Cherenkov (photon quartic larger)':(d,0.0)}.items():
        ps=np.geomspace(1e-3,0.3,400); thr=None
        for p in ps:
            xs=np.linspace(1e-3,1-1e-3,2001)
            if 'conversion' in name: ex=E(p,0,eg)-E(xs*p,m,ef)-E((1-xs)*p,m,ef)
            else: ex=E(p,m,ef)-E((1-xs)*p,m,ef)-E(xs*p,0,eg)
            if ex.max()>0: thr=p; break
        print(f"   gap {d}: {name}: threshold p = {thr:.4g}, so p/(m^2/d)^(1/4) = {thr/(m*m/d)**0.25:.3f}")
mE=0.511e-3; aG=1/1.22e19
for d,c in [(0.0326,None)]:
    pass
