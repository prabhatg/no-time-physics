"""Natural scales and signed lepton spacing. Energies in eV."""
from math import sqrt,asinh,sinh,pi,log,hypot
hc=1.973269804593025e-7
lam=1.1e-52
H=sqrt(lam/3)
b=2*hc*H
lp2=6.67430e-11*1.054571817e-34/299792458**3
e,u,t=510998.95069,206.7682827,3477.23
print('H b eta_e eta_mu eta_tau',H,b,*[asinh(e*x/b) for x in [1,u,t]])
print('G dimensionless, unit, multiplier',lam*lp2,3/(64*pi),3/(64*pi*lam*lp2))
print('contact scale 3 kappa hbar c n/16',3*8*pi*lp2*hc*1e30/16)
print('one metre |Z-1|, one second Z-1',H**2/2,(H*299792458)**2/2)
for a in [1,-1]:
    r=b*sinh(2*asinh(e*u/b)-a*asinh(e/b))/e
    print('sign electron',a,'tau/e, tau GeV',r,r*e/1e9)
    for j,(y,sig) in enumerate([(t,.23),(1776.93e6/e,.09e6/e)]):
        # condition on the calibration values exactly
        sd=sig
        z=(r-y)/sd
        logBF=-z*z/2+log(y*log(1e5)/(sqrt(2*pi)*sd))
        print('reference',j,'delta/SD, lnBF(local Gaussian only)',z,logBF)
        C=(a+y)/(2*u)
        B=e*sqrt((u*u-a*y)/(C*C-1))
        print('inverse MeV, Lambda',B/1e6,3*(B/(2*hc))**2)
        assert abs(2*asinh(e*u/B)-asinh(a*e/B)-asinh(y*e/B))<1e-12
    assert r>4e4
print('eta spacing error (all positive)',asinh(e*t/b)-2*asinh(e*u/b)+asinh(e/b))
G=lp2/(hc/1e12)**2
print('mixed AA TeV^-2, epsilon, scale TeV',3*pi*G,.75*G,1/sqrt(.75*G))
