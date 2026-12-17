# Heavy unscreened branch: order-of-magnitude numbers (numerical, heuristic)
import math
hbarc=1.97327e-7      # eV m
MP=2.435e27           # reduced Planck mass, eV
p=0.0086543123993
H0=67.4e3/3.0857e22*6.582e-16   # eV
rhoL=0.685*3*H0**2*MP**2
print("rho_Lambda^(1/4) = %.3g meV"%(rhoL**0.25*1e3))
for N in (10,):
    m=rhoL**0.25*(64*math.pi**2/N)**0.25
    print("N=%d: m with N m^4/(64 pi^2)=rho_Lambda: %.3g meV, range %.3g um"%(N,m*1e3,hbarc/m*1e6))
print("Eot-Wash 2020 strength-1 bound 38.6 um -> m > %.3g meV"%(hbarc/38.6e-6*1e3))
m=6.3e-3
L3=(m**2*MP*math.sqrt(p))**(1/3)
print("Lambda3=(m^2 M sqrt p)^(1/3) = %.3g MeV, length %.3g fm"%(L3/1e6,hbarc/L3*1e15))
kinv2=(m/hbarc)**2
for name,rs,R in [("Sun",2.95e3,6.96e8),("neutron star",4.13e3,1.2e4),("1 kg at 1 cm",1.485e-27,1e-2)]:
    print("load T=r_s/(p m^2 R^3) for %s: %.2g"%(name,rs/(p*kinv2*R**3)))
print("plasma temperature where H=m (g*=106.75): %.3g TeV"%(math.sqrt(m*MP*math.sqrt(90)/(math.pi*math.sqrt(106.75)))/1e12))
