# Agent B new estimate: can the cold volume field be the shared phase reference?
from math import pi, sqrt
M=2.435e27; m=0.02; hbarc=1.97327e-7  # eV m
eVinv_s=6.582e-16
rho_loc=0.4e9*(1.97327e-5)**3   # 0.4 GeV/cm^3 in eV^4
for name,rho,v in (("local halo",rho_loc,1e-3),):
    n=rho/m; lam=2*pi/(m*v); occ=n*lam**3
    tc=2*pi/(m*v*v)
    eps=sqrt(rho/(3*M*M*m*m))
    print(f"{name}: rho={rho:.3e} eV^4, eps={eps:.3e}, de Broglie length={lam*hbarc*100:.2f} cm, occupation per coherence volume={occ:.2e}")
    print(f"   coherence time={tc*eVinv_s:.2e} s = {tc*m/(2*pi):.2e} oscillations; level spread sqrt(occ)={sqrt(occ):.2e}")
    print(f"   A's sqrt(N) theorem: reference supports ~occ/b uses; with b~eps per use, ~{occ/eps:.1e} uses")
    print(f"   uses for one bit of relative phase ~1/eps^2 = {1/eps**2:.2e}; uses per coherence time needed rate {1/eps**2/(tc*eVinv_s):.1e} per s")
eps_c=3.69e-32
print(f"cosmic mean (A): eps={eps_c}, 1/eps^2={1/eps_c**2:.2e}")
