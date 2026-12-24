"""Independent checks, in-phase worst-case stress tests, not measured residuals."""
from math import pi
a=980.665
s=1497.
rho=997.
omega=2*pi*10000
strain=a/(omega*s)
P=rho*s*a/omega
T=298.15
u=42.577e12
D=-2/3
kiso=(-1.612e-4+5.945e-7*T)*1e-11
dtdp=T*2.573e-4/(rho*4181.)
ks=kiso+(-1.025e-2+5.945e-7)*1e-6*dtdp
print("P_Pa,strain,dT/dP,isothermal,adiabatic",*[f'{x:.8g}' for x in [P,strain,dtdp,kiso,ks]])
for name,nu1 in [('water/TSP isothermal',u*kiso*P),('water/TSP adiabatic',u*ks*P),('water-density',u*D*(-9.032e-6)*strain),('oxygen-density',u*D*0.062e-9*155*strain)]:
    eps=1e-4
    print(name,'uHz (1T, 0.1T, 1% spread 1T, 4-setting mean residual, max phase leakage if eps=1e-4)',*[f'{x:.8g}' for x in [nu1,.1*nu1,.01*abs(nu1),.275*eps*nu1,.04/(.275*eps*abs(nu1))]])
print('oxygen apparent linewidth modulation uHz from 2MHz scale',1e6*(1/2.465-1/3.388)*strain/pi)
print('fixed gradient T/m for target',.664/u*omega**2/a)
skin=(2*8.9e-4/(rho*omega))**.5
wall=(a/omega)*2**.5/(2*skin)/(2*pi)*1e6
print('skin depth m, near wall vortex uHz, leakage wall uHz, leakage bulk uHz',skin,wall,1e-10*wall,1e-10*a/(4*pi*s)*1e6)
print('wave number per m, effective amplitude displacement m', omega/s,a/omega**2)
