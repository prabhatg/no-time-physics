"""Agent B replay of LAW-0438 (#930). Own code."""
from math import pi
hbar=1.054571817e-34; kB=1.380649e-23; G=6.67430e-11
T=2.7255; c=1.00114887
tau=c*hbar/(2*kB*T)
print("== 1. response time tau = c*hbar/(2 kB T_CMB) = %.4e s (A: 1.403e-12)"%tau)
rho=5514.0                                   # mean density of Earth, kg/m^3
gamma=4*pi*G*tau*rho/3
a=1.495978707e11; yr=3.15576e7
print("== 2. self-drag rate gamma = 4 pi G tau rho/3 = %.4e /s (A: 2.1626e-18)"%gamma)
print("   circular orbit under drag -gamma v: da/dt = -2 gamma a = %.2f m/yr (A: 20.4)"%(2*gamma*a*yr))
print("   fractional change per year %.3e (A: -1.365e-10)"%(-2*gamma*yr))
