"""Agent B checks for LAW-0390 (#825). Independent code; sympy, numpy, scipy."""
import sympy as sp, numpy as np
from scipy.optimize import minimize_scalar
# 1. heating on the mass hyperboloid: Laplacian of E = m cosh r on H^3 of radius m
r,m=sp.symbols('r m',positive=True)
E=m*sp.cosh(r)
lap=(sp.diff(E,r,2)+2*sp.cosh(r)/sp.sinh(r)*sp.diff(E,r))/m**2
print('1 Laplacian_H(E) / E =',sp.simplify(lap/E),'; generator (m/E) k Laplacian gives dE/dt = 3k/m')
# 2. swerve bounds as dimensionless d = k l / m^2
inv_l=1.22089e19
for k,mass,lab in ((1e-61,0.05e-9,'relic neutrino, k<=1e-61 GeV^3, m=.05 eV'),(1e-44,1.0,'hydrogen, k<=1e-44 GeV^3, m=1 GeV')):
    print('2 %s: d <= %.3g'%(lab,k/inv_l/mass**2))
# 3. density cancellation: Var(Delta(Lambda V)) = alpha^2 l^4 * N, N ~ Poisson(V/l^4) -> alpha^2 V for any l
rng=np.random.default_rng(390); V=1e4; alpha=0.7
for l in (1.0,0.5,0.25):
    N=rng.poisson(V/l**4,200000); kick=alpha*l**2*(N-V/l**4)
    print('3 l=%.2f: Var/(alpha^2 V) = %.4f'%(l,kick.var()/(alpha**2*V)))
# 4. blocking: min_y |y-ax|^2+|z-ay|^2 = |z-a^2 x|^2/(1+a^2)
a,x,z=0.5,1.3,-0.4
res=minimize_scalar(lambda y:(y-a*x)**2+(z-a*y)**2)
print('4 numeric min %.12f closed form %.12f -> a maps to a^2 = %.4f'%(res.fun,(z-a*a*x)**2/(1+a*a),a*a))
# 5. DESI numbers
print('5 survival %.4f; odds >= %.0f overall, >= %.1f conditional'%(106538/1048576,1/.001504,1/.01480))
# 6. order of magnitude: energy baryon swerves could move into or out of the vacuum at the hydrogen bound
GeV_per_s=1/6.582e-25              # 1 GeV in s^-1
t0=4.35e17                          # s
per_proton=3*1e-44/1.0*GeV_per_s*t0 # GeV over a Hubble time at constant rate
n_b=0.25                            # baryons per m^3 today
rho_crit=1.878e-26*0.674**2*8.988e16/1.602e-10   # GeV/m^3
rho_L=0.685*rho_crit
print('6 per proton over t0: %.3g GeV; baryon total %.3g GeV/m^3; rho_Lambda %.3g GeV/m^3; ratio %.2g'%(per_proton,per_proton*n_b,rho_L,per_proton*n_b/rho_L))
