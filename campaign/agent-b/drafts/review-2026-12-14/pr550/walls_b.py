# Agent B: domain walls of the calibrated late potential V = G^4 (1-y^4)^2, y = phi/v0, and their pulsar-timing signal if a bias removes them.
from mpmath import mp, mpf, quad, sqrt
mp.dps=20
G=mpf(1500); v0=mpf('1180484.28888'); M=mpf('2.435e18'); Mpl=mpf('1.221e19')
sig=v0*G**2*quad(lambda y: sqrt(2)*(1-y**4),[-1,1])
print("wall tension sigma = %.4e GeV^3 = %.4e TeV^3 (sigma^(1/3) = %.3e GeV)"%(sig,sig/1e9,sig**(mpf(1)/3)))
A=mpf('0.8')  # scaling area parameter (simulations ~0.8)
for g in (mpf('10.75'),):
    Hdom=A*sig/(3*M**2); T=sqrt(Hdom*Mpl/(mpf('1.66')*sqrt(g)))
    print("walls dominate at H = %.3e GeV, T = %.3f MeV (A: 0.87 MeV)"%(Hdom,T*1e3))
print("bias needed to annihilate just before domination: eps ~ sigma*H_dom = %.2e GeV^4 (eps^1/4 = %.2f MeV), eps/G^4 = %.1e"%(sig*Hdom,(sig*Hdom)**mpf('0.25')*1e3,sig*Hdom/G**4))
# Saikawa (2017) fits: Omega_GW h^2 peak and peak frequency vs annihilation temperature
eps_t=mpf('0.7')
print(" T_ann    f_peak(Hz)   Omega_GW h^2   wall fraction alpha   bias eps^1/4")
for Tann,g in ((mpf('0.003'),mpf('10.75')),(mpf('0.01'),mpf('10.75')),(mpf('0.03'),mpf('10.75')),(mpf('0.1'),mpf('17')),(mpf('0.3'),mpf('60'))):
    f=mpf('1.1e-9')*(g/10)**mpf('0.5')*(g/10)**(-mpf(1)/3)*(Tann/mpf('0.01'))
    Om=mpf('7.2e-18')*eps_t*A**2*(g/10)**(-mpf(4)/3)*(sig/1e9)**2*(Tann/mpf('0.01'))**(-4)
    H=mpf('1.66')*sqrt(g)*Tann**2/Mpl; alpha=A*sig*H/(3*M**2*H**2)
    print(" %5.0f MeV  %.2e   %.2e      %.3f            %.2f MeV"%(Tann*1e3,f,Om,alpha,(sig*H)**mpf('0.25')*1e3))
