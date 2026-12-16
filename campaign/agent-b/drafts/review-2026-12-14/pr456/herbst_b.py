"""Agent B, LAW-0210 review. (1) The Herbst constant behind pi alpha W/4 <= 1. (2) What changes for spin-1/2 matter.
(3) Scale conventions and the EFT contact table. NUMERICAL (mpmath)."""
from mpmath import mp, mpf, quad, log, pi, sqrt, inf
mp.dps=30
I = quad(lambda x: log((1+x)/abs(1-x))/x, [0,1,2,inf])
print("Int_0^inf log((1+x)/|1-x|) dx/x =", mp.nstr(I,20), " pi^2/2 =", mp.nstr(pi**2/2,20))
# Two-body relative kinetic 2|p| vs attraction kappa/r: stable iff kappa/2 <= gamma_c of the one-body operator |p| - gamma/r.
alpha=1/mpf('137.036'); W=mpf('174.4710131694')
kappa=alpha*W
herbst=2/pi                       # spinless (Herbst / Kato) critical constant
br=2/(pi/2+2/pi)                  # Brown-Ravenhall (positive-energy projected Dirac) critical constant, Evans-Perry-Siedentop 1996
dirac=mpf(1)                      # Dirac-Coulomb: distinguished self-adjoint extension exists for gamma<1
print("kappa = alpha W =", mp.nstr(kappa,12), "; kappa/2 =", mp.nstr(kappa/2,12))
for name,gc in [("spinless (Herbst) 2/pi",herbst),("Brown-Ravenhall 2/(pi/2+2/pi)",br),("Dirac-Coulomb 1",dirac)]:
    print(f"  {name}: gamma_c = {mp.nstr(gc,10)}, (kappa/2)/gamma_c = {mp.nstr(kappa/2/gc,10)}")
# scales
B=8*log(2)/3; MP=sqrt(B/(2*pi)); C=mpf('43.59818447443')
print("slope C^-1/2 =", mp.nstr(1/sqrt(C)/MP,12), "M_P (A .2792277875)")
print("inverse rms 1/sqrt(6C) =", mp.nstr(1/sqrt(6*C)/MP,12), "M_P (A .1139942669)")
for name,f in [("1/sqrt(3C)",3),("1/sqrt(2C)",2),("1/sqrt(6C)",6),("1/sqrt(10C)",10)]:
    v=1/sqrt(f*C)/MP; print(f"  {name}: {mp.nstr(v,7)} M_P, vs paired .113423: {mp.nstr(v/mpf('0.113423346')-1,4)}")
p,c=mpf('0.113423346'),mpf('0.1346190173214')
print("101 p =",mp.nstr(101*p,8)," 99 c =",mp.nstr(99*c,8), " disjoint:", 101*p<99*c)
# EFT contact: dE/B0 = -8 C mu^2 alpha^2 (tower units)
tu=mpf('1.22089e19')/MP; me=mpf('0.51099895069e-3')/tu
for name,mu in [("positronium",me/2),("point hydrogen",me*mpf('1836.152673426')/(1+mpf('1836.152673426')))]:
    print(f"{name}: dE1/B0 = {mp.nstr(-8*C*mu**2*alpha**2,6)}")
