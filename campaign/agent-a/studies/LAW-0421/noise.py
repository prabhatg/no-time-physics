"""Massless vacuum pole. First-order in a. SI."""
from fit421 import endpoint
from inputs421 import fmt,H
from math import pi, sin,sqrt,exp,cos
from scipy.integrate import quad
from scipy.special import k0
a=endpoint('Cassini','T')
G=6.67430e-11; h=1.054571817e-34; c=299792458.; tp=sqrt(h*G/c**5)
def n(x):return x-sin(x) if x>.01 else x**3*(1/6-x*x/120+x**4/5040-x**6/362880)
k=1-2**(-1.5)
J,err=quad(lambda x:x*k0(x)*n(x),0,120,epsabs=3e-13,epsrel=3e-13)
print('a |d| tP moment relative_below_1e-8',fmt(a,sqrt(a),tp,J),bool(abs(2*J/(pi*k)-1)<1e-8))
assert abs(2*J/(pi*k)-1)<1e-8
out=[]
for r in (1000.,2000.):
    D=G*a/r**2*k
    S_int=2*tp**2*a*c/r*J
    est=c**4/(pi*h*r)*S_int
    out.append(est)
    assert abs(est/D-1)<1e-8
    print('r Newton extra integral static_y',fmt(r,G/r**2*k,D,est,G*a/(r*c*c)*(1-1/sqrt(2))))
    for x in (2,2*pi*r/c):
        asd=2*tp*sqrt(a*c/r*n(x))
        print('x Hz ASD white_ref_ratio',fmt(x,x*c/(2*pi*r),asd,sqrt(2)*1.3e-16/asd))
assert abs(out[0]-4*out[1])<1e-12*out[0]
print("twoscale zero to relative 1e-12")
# Dimensionless Einstein field phi=sqrt(4 pi G) times canonical field (c=hbar=1)
print('kinetic Omega, kinetic-only w, 1+w if Omega=.7, |Gdot/G| per yr',fmt(.1**2/3,1,2*.1**2/(3*.7),2*sqrt(a)*.1*H))
# dark matter, classical monochromatic oscillation, no stochastic correction
rho=.4*1.782661922e-27*1e6
w=1e-20/6.582119569e-16
phi=sqrt(8*pi*G*rho)/w
de=sqrt(endpoint('Satellite','E'))
print('DM Hz range_m phi alpha_osc Yb_ratio_amp',fmt(w/(2*pi),c/w,phi,phi*de,6.95*phi*de))
print('Th alpha-term amplitude and sensitivity error',fmt(5900*phi*de,2300*phi*de))
print('G solar mass annual |mu| amplitude proxy',fmt(.95*.944449419*endpoint('Satellite','G')*1.65e-10))
print('1 kJ imported mass increase kg and extra radial acceleration at 1m',fmt(1000/c**2,G*a*1000/c**2))
print('52.32um short enhancement at lambda and at 2lambda (1/3 case)',fmt(2/exp(1)/3,3/exp(2)/3))
print('E3 alpha drift threshold sample (Yb)',fmt(-6.95*sqrt(endpoint('DriftAlpha','E'))*.1*H))
b=endpoint('DriftG','T')
print('LLR conditional a transverse ASD_1Hz',fmt(b,G*b/1e6*k,2*tp*sqrt(b*c/1000*n(2*pi*1000/c))))
print('LLR and Cassini crossover |dotphi/H| ',fmt(.1*sqrt(b/a)))
