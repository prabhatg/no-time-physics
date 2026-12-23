"""QCD-pinned scalar and an independent Newtonian half-space residual check."""
from math import sqrt,pi,exp,log,erf
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
M=2.435e18
hc=1.97326980459e-16 # GeV m
chi=.07544**4
F=sqrt(2)*M
K=36*chi/F**2
L=hc/sqrt(K)
R=6371e3
AU=149597870700.
Rs=6.957e8
G=6.67430e-11
c=299792458.
print('chi GeV4, phi GeV, pole eV, bare range m, induced range m',chi,F,sqrt(K)*1e9,L,L*sqrt(3))
print('gs gp for 939 MeV scalar times unit neutron phase',(.939/F)**2)
print('Earth h/c^2 lower scale kg/m3 for chi_response=alpha=1 at KR^2=1',c*c/(8*pi*G*R**2))
# surface potential ratio of Yukawa to Newton, uniform sphere.
def shape(x):
    if x<.1:
        return exp(-x)*(1+x*x/10+x**4/280+x**6/15120)
    return 1.5*((x-1)+(x+1)*exp(-2*x))/x**3
for x in [.001,.08,.3,1.,10.,R/L]:
    # Independent integration over shells
    y=quad(lambda z:1.5*z*(exp(-x*(1-z))-exp(-x*(1+z)))/x,0,1,epsabs=1e-15)[0]
    assert abs(y/shape(x)-1)<1e-10
x=R/L
A=shape(x)*(1+x)
print('Earth x, surface value ratio, force ratio, measured k, gap nHz, theta_bar, dn e cm',x,shape(x),A,-A/(2*(1+A)),-5.206191*A/(1+A),6*6.96e-10*shape(x),2.4e-16*6*6.96e-10*shape(x))
# Outside the source, d(ln F)/d(ln N) for the *direct* scalar response.
def Sun(x):
    z=x*Rs/AU
    return (x*L/AU)**2*(1+x)*exp(-(x-z))*shape(z)
opt=minimize_scalar(lambda x:-Sun(x),bounds=(.01,40),method='bounded')
print('Sun x, maximum slope, annual d_n, alpha',opt.x,-opt.fun,-opt.fun*2.4e-16*6*1.65e-10,(opt.x*L/AU)**2)
# exterior support bound for positive source inside Rs at fixed total mass
b=1-Rs/AU
upper=(L/AU)**2*(4*exp(-2)+27*exp(-3))/b**5
print('Sun conservative slope bound all sources',upper)
assert -opt.fun<upper
# Earth tower. No fit to site topography. Surface G* density product explicit.
for rho in [2000,2700,3300]:
    y,u=-60e-8,95e-8
    delta=2*pi*G*rho*L*(exp(-465/L)-1)
    print('tower kg/m3, delta m/s2, z, ln L vs zero, log BF free alpha[-2,2] vs zero',rho,delta,(delta-y)/u,(y*y-(y-delta)**2)/(2*u*u),log(sqrt(2*pi)*u/abs(delta)/4)+.5*(y/u)**2)
print('QCD axion unit slope L threshold R/ell',R/L)
print('Cassini matched k upper and gap nHz', (2.1+1.96*2.3)*1e-5/4,10.41238*(2.1+1.96*2.3)*1e-5/4)
print('annual dn per anomaly unit and constant lift 1 km',2.4e-16*1.65e-10,2.4e-16*6*9.80665*1000/c**2)
# Reuse LAW-0258/0259 alignment and finite-body screens.
for name,theta in [('oldLab',1e-22),('Earth',6*6.96e-10),('annual',6*1.65e-10),('pinnedSurface',6*6.96e-10*shape(x))]:
    print('screen',name,'remaining, max |delta| equal-cosine no cancellation',1e-10-abs(theta),2*max(0,1e-10-abs(theta)))
print('nuclear finite-size upper fraction',.5*(6e-15/L)**2)
print('source density kg/m3 and trace ratio for uniform interior')
for rho in [2700,5514]:
    trace=rho*c**2/1.602176634e-10*hc**3
    print(rho,trace/(6*chi))
