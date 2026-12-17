# Agent B independent checks of LAW-0258 (#554)
import math
M=2.435e18; mp=0.938272; GeV_to_eV=1e9
for c4 in (0.0750,0.0755,0.0760):
    chi=c4**4; f=math.sqrt(M*mp); m=math.sqrt(2*chi)/f
    print(f"chi^1/4={c4*1e3:.1f} MeV: f={f:.4e} GeV, m={m*GeV_to_eV*1e3:.4f} meV, range={1.97327e-16/(m)*1e6:.2f} um")
chi=0.0755**4; f=math.sqrt(M*mp)
# standard QCD axion mass at same f (m_a = 5.69 ueV * 1e12 GeV / f)
ma=5.69e-6*1e12/f; print(f"standard QCD axion at f={f:.3e}: m_a={ma*1e3:.3f} meV; ratio to A's m: {math.sqrt(2*chi)/f*1e9/ma:.3f} (sqrt2 = {math.sqrt(2):.3f})")
beta=1/math.sqrt(6); eps=beta*f/M; print("epsilon = beta f/M =", eps)
# misalignment relic estimate (Omega h^2 ~ 0.12 (f/5e11)^1.17 theta^2) -- order of magnitude only
print("misalignment Omega h^2 / theta^2 ~", 0.12*(f/5e11)**1.17)
# Delta N_eff for thermal decoupling
for g in (106.75, 86.25, 61.75, 17.25):
    print(f"thermal decoupling at g*={g}: dNeff={4/7*(10.75/g)**(4/3):.4f}")
print("ACT sigma 0.11 / 0.0628 =", 0.11/0.06282)
# instability rate vs Hubble near 6 GeV
mphi=8.06e-17
for T,g in ((4,75.75),(6,80.0),(8,86.25)):
    H=math.sqrt(math.pi**2*g/90)*T**2/M
    print(f"T={T} GeV: H={H:.3e} GeV, m_phi/H={mphi/H:.2f}")
H4=math.sqrt(math.pi**2*75.75/90)*16/M; H8=math.sqrt(math.pi**2*86.25/90)*64/M
dt=1/(2*H4)-1/(2*H8); print(f"time from 8 to 4 GeV = {dt:.3e} GeV^-1; max e-folds of growth at |m_phi| = {mphi*dt:.2f}")
# angle shift sourced by matter: theta ~ eps * rho / chi
for name,rho in (("lab (5.5 g/cc)",5.5e3*5.61e26*(1.97327e-16)**3),("nuclear density",0.16*0.938*(0.197327)**3)):
    print(f"{name}: rho={rho:.3e} GeV^4, induced angle ~ eps rho/(2 chi) = {eps*rho/(2*chi):.2e}")
# m^4 vs dark energy
rhoL=(2.25e-12)**4; m=math.sqrt(2*chi)/f; print("m^4 / rho_Lambda =", m**4/rhoL)
# what v0 would be if the inflaton phase were this angle (v0 = f)
print("current v0 / f =", 1180484.29/f)
