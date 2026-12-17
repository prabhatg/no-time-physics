# Agent B independent checks of LAW-0259 (#556)
import math
M=2.435e18; mp=0.938272; f=math.sqrt(M*mp); chi=0.0755**4; hbarc=1.97327e-7  # eV m
print(f"f = {f:.5e} GeV")
G=1552499.; H0=G**2/(math.sqrt(3)*M); mI=math.sqrt(32)*G**2/f
print(f"G={G:.0f} GeV: H0={H0:.3e} GeV, mI=sqrt(32)G^2/f={mI:.1f} GeV, r~2H^2/(pi^2 M^2 P)={2*H0**2/(math.pi**2*M**2*2.1e-9):.2e}")
# dark radiation floor from duplicate sector
k=(43/7)*(10.75/106.75)**(1/3); print(f"coefficient (43/7)(10.75/106.75)^(1/3) = {k:.4f}; V=2/3 gives {k*0.5:.4f}")
for dN in (0.3,0.1,0.06):
    r=dN/k; print(f"dNeff<{dN}: visible fraction V > {1/(1+r):.4f}  (dark/visible < {r:.4f})")
# axion-photon coupling, KSVZ E/N=0
alpha=1/137.036
for c in (1.88,1.92,1.96): print(f"g_agamma (E/N=0, {c}) = {alpha*c/(2*math.pi*f):.4e} GeV^-1; CAST gap {5.8e-11/(alpha*c/(2*math.pi*f)):.1f}x")
# monopole-dipole
gs=mp/(math.sqrt(6)*M); Cn=0.074; gn=Cn*0.939565/f; lam=hbarc/5.333e-3
print(f"g_s={gs:.3e}, g_n(max)={gn:.3e}, |gs gn| lambda^2 = {gs*gn*lam**2:.3e} m^2; PSI gap {8.3e-28/(gs*gn*lam**2):.2e}")
# supernova margin
print("f / 1.5e9 =", f/1.5e9, "; f / 1.0e9 =", f/1e9)
# masses and ranges with and without duplicate sector
for name,m in (("one sector (visible only)",math.sqrt(chi)/f),("two aligned sectors",math.sqrt(2*chi)/f)):
    print(f"{name}: m={m*1e12:.3f} meV, range={hbarc/(m*1e9)*1e6:.2f} um")
# ROUGH torsion limit model: interpolate log(alpha_lim) linearly between A's two quoted points
l1,a1=39.465,1/3*2.77; l2,a2=37.00,1/3*3.53
s=math.log(a2/a1)/(l1-l2); print(f"A's quoted limits: alpha_lim={a2:.3f} at {l2} um, {a1:.3f} at {l1} um; slope {s:.3f} per um")
lam_cross=l1+math.log(a1/(1/3))/s; print(f"ROUGH extrapolation: alpha_lim = 1/3 at about {lam_cross:.1f} um -> m >= {hbarc/(lam_cross*1e-6)*1e3:.2f} meV")
lam1=hbarc/(math.sqrt(chi)/f*1e9)*1e6; print(f"ROUGH: one-sector range {lam1:.1f} um has alpha_lim ~ {a1*math.exp(-s*(lam1-l1)):.3f} vs predicted 0.333")
