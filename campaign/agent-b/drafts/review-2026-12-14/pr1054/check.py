# Agent B check of LAW-0499 (#1054)
import numpy as np
rng=np.random.default_rng(4)
# Track B: projection (Schur complement) inequality A(CF-E^2) >= F B^2 - 2 E B D + C D^2
worst=1e9
for _ in range(20000):
    n=rng.integers(2,7); X,Y,Z=rng.normal(size=(3,n))
    A,B,C,D,E,F=X@X,X@Y,Y@Y,X@Z,Y@Z,Z@Z
    if C*F-E*E<1e-9: continue
    worst=min(worst,A*(C*F-E*E)-(F*B*B-2*E*B*D+C*D*D))
print("two-witness projection inequality, min slack over 20000 random cases:",round(worst,10),"(>= 0)")
# Correlated-score falsifier: V=0.8, two correlations 0.5 each
V=0.8; print("budget 1-V^2 =",1-V*V,"; two scores of 0.5 need",0.5**2+0.5**2)
# Population threshold for imitating the matched LAW-0498 response: 2 sqrt(eta(1-eta)) >= 0.6898979
a=0.6898979; eta=(1-np.sqrt(1-a*a))/2; print("minimum even-level population to imitate:",round(eta,4))
# random check of F <= 4 eta (1 - eta) over sector-resolved two-level blocks
worst2=1e9
for _ in range(20000):
    k=rng.integers(1,6); a_=rng.random(k); b_=rng.random(k); s=(a_+b_).sum(); a_/=s; b_/=s
    c=np.sqrt(a_*b_)*rng.random(k); Fphi=(4*c*c/(a_+b_)).sum(); e=a_.sum()
    worst2=min(worst2,4*e*(1-e)-Fphi)
print("F_phi <= 4 eta(1-eta), min slack:",round(worst2,10))
# Harmonic test values at first visibility 1/sqrt5
print("1/sqrt5 =",round(1/np.sqrt(5),4),"; predictions 1/3, 1/sqrt17, 5/sqrt1321 =",round(1/3,4),round(1/np.sqrt(17),4),round(5/np.sqrt(1321),4))
