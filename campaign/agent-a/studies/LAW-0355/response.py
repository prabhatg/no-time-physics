"""Exploratory intervention, map to inherited calibrations and gain controls."""
import numpy as np
from math import pi,sin,cos,log,exp,sqrt
from stress import eta,p,dp,cost
from network import run
from scipy.stats import norm
j=2/47
q=exp(-1)/2
print('phase intervention per unit j, ratio and fixed-gain observations')
def D(u):
    return log((47-2*cos(u))/45)
u=pi/2
for v in (.5,1.,u,2.,pi):
    w=q*p*D(v);h=q*dp*D(v)
    J=q*p*2*sin(v)/(47-2*cos(v))
    print(*('%.9g'%x for x in (v,w,h,J,h/3)))
# Mixed derivative, computed at two resolutions from the action itself.
def population(angle,strain):
    from scipy.integrate import quad
    from stress import pdf
    b=exp(-4*strain)
    # For b < 1, continuation beyond r=1 enters at order strain^3.
    # Integrate over actual triangular time differences using a one-sided
    # fourth-order stencil from negative strains only (b >= 1).
    assert strain<=0
    return q*D(angle)*(1-quad(lambda r:(1-b*r)**2*pdf(r),0,1/b)[0])
for step in [.002,.001]:
    def derivative(x):
        return sum(c*population(x,-i*step) for i,c in enumerate([25,-48,36,-16,3]))/(12*step)
    mixed=(derivative(u+step)-derivative(u-step))/(2*step)
    assert abs(mixed/(q*dp*j)-1)<1e-6
    print('step, dphase dshape, normalized moment',step,'%.9g %.9g'%(mixed,mixed/(3*q*p*j)))
# Current and curl vary differently. Under phase reversal J flips, cost stays.
assert D(-u)==D(u)
print('phase even, current odd',D(-u)==D(u),sin(-u)==-sin(u))
a=np.array([run(i,d) for d in (1,3) for i in range(64)])
print('integrated, finite difference, sourced checks',*[max(x)<v for x,v in zip(a.T[[1,3,5]],[1e-10,1e-9,1e-10])])
# Nominal few-mode power for testing residual slope p=2 vs p=4 with independent size groups.
# Circular Gaussian mode -> variance of log RMS is trigamma(m)/4
from scipy.special import polygamma
x=np.log([6,8,10,12,16])
sd=sqrt(polygamma(1,64)/(4*sum((x-x.mean())**2)))
print('Gaussian log-RMS SE power for exponent gap two','%.8g %.8g'%(sd,norm.cdf(2/sd-norm.ppf(.975))))
# Two-branch reconstruction. One-loop tadpole inputs, order lambda.
IX=(4*log(4)-6)/(48*pi*pi); IY=(6*log(3)-6)/(48*pi*pi)
delta=IX-IY
print('pole test Delta, inferred lambda, shift sum, rho, SE per independent squared mass at 80 percent approximate')
for t in [0.,.25,.5,.75,1.]:
    c=IY+t*delta
    for lam in [0.,.01,.1,1.]:
        x=lam*(IX-c);y=lam*(IY-c)
        inferred=(x-y)/delta
        rho=3*lam*((IX-c)**2-(IY-c)**2)
        assert abs(inferred-lam)<1e-12 and abs(rho-3*delta*(x+y))<1e-15
        if lam==.1:print(*('%.9g'%v for v in (delta,inferred,x+y,rho,abs(x+y)/sqrt(2)/(norm.ppf(.975)+norm.ppf(.8)))))
# Any offset independent of twists drops from the difference, a twist-dependent offset does not.
print('illustrative scalar only: Poisson sigma, alpha at ellP, .685/alpha')
P=p*q
sigma=cost*sqrt(P*(1-P))
alpha=8*pi*sigma/(3*sqrt(.123080343))
print('%.9g %.9g %.9g'%(sigma,alpha,.685/alpha))
print('mass meV, range micron, Omega h2 per thermal real degree, n needed cm^-3')
for mass in [5.11,6.377,7.96]:
    print(mass,'%.8g %.8g %.8g'%(197.3269804/mass,mass*.001*7.52/10536.7,.12*10536.7*1000/mass))
