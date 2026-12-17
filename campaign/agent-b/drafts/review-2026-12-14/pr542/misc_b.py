# Agent B: small independent checks of LAW-0252 numbers
import numpy as np
# 1) N_rad for pivot k=.05/Mpc
M=2.435e18; A=1500.**4; H0=np.sqrt(A/(3*M**2)); k=0.05*1.97327e-14/3.08568e24
Trad=(30*A/(106.75*np.pi**2))**0.25; T0=0.234865e-12
print('N_rad = %.3f'%np.log(H0/k*T0/Trad*(3.91/106.75)**(1/3)))
# 2) helicity dot-product modulus (1+cos th)/2 for opposite-helicity unit polarizations
for th in [0.3,1.0,2.0,2.9]:
    ep=np.array([1,1j,0])/np.sqrt(2); em=np.array([np.cos(th),-1j,-np.sin(th)])/np.sqrt(2)
    print('theta=%.1f |e+.e-|=%.6f (1+cos)/2=%.6f'%(th,abs(ep@em),(1+np.cos(th))/2))
# 3) modulated chiral anomaly: response 1/(1+(2 pi l/period)^2), l = 2 um
for P in (4,12,40): print('period %d um: response %.3f'%(P,1/(1+(2*np.pi*2/P)**2)))
print('5-sigma uncertainty at 4 um: %.4f'%(1/(1+(np.pi)**2)/5))
# 4) sensitivity gaps
print('running gap vs Planck sigma .0067: %.2f ; dNeff gap vs ACT .13: %.2f'%(0.0067/0.00109,0.13/0.0251))
# 5) A's perturbative two-vector width at 10.78 GeV, f/M=.0025
f=0.0025*M; mphi=10.78; G=2*mphi**3/(64*np.pi*f**2); m=5e-12
print('width %.3e GeV ; fraction in 5200/m: %.3e'%(G,G*5200/m))
