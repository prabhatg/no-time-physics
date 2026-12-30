"""Independent conditional Young et al. Fig. 4b calculation. No shot-level files."""
import math as m
from statistics import NormalDist
from fractions import Fraction as F

# Quarter-turn phase averaging. The common local oscillator reads the two
# atoms as cos(phi) and cos(phi+delta). Averaging over four quadratures
# gives the ideal product-state correlation. Mixed product states attenuate it.
for delta in (0., .15, .7, m.pi, 2*m.pi):
    c=sum(m.cos(n*m.pi/2)*m.cos(n*m.pi/2+delta) for n in range(4))/4
    assert abs(c-.5*m.cos(delta))<1e-14
# With weights R, a, a, h, one stop, one single-site event on either
# site, or a joint phase step respectively, quarter-turn products obey
# Z_n = (R Z_(n-1) + i a Z_n - i a Z_n + h Z_n)/(R+2a+h).
checks=0
for R in (1,2,7):
    for a in (0,1,8):
        for h in (0,6):
            z=F(1)
            for n in range(1,17):
                last=z
                z=F(R,R+2*a)**n
                assert (R+2*a+h)*z==R*last+h*z
                assert z<=F(R,R+2*n*a)
                checks+=1
print('quarter-turn recursion and one-stop bounds',checks)
nu=429228066418008.3
rate=4*m.pi*nu
t,sd=14.6,.7
lo=t-NormalDist().inv_cdf(.975)*sd
def calc(z):
    print('alpha residual %.10g | illustration xi for quarter turn (m) %.10g'%(z,1.2e-6/-m.log1p(-z)))
print('lower fitted crossing %.10g s'%lo)
print('quarter turn independent, one-stop maximum normalized visibility at mean crossing %.10g'%(1/(1+t*rate)))
print('quarter turn independent, upper crossing %.10g s'%(m.expm1(1)/rate))
print('any N')
calc(m.expm1(1)/(rate*lo))
print('sharp stop')
calc(1/(rate*lo))
for r in (1,.8):
    print('initial alignment %.2f, any-N bound %.10g'%(r,(m.e/r-1)/(rate*lo)))
p=(1/m.e-.25)/.75
assert abs(p+(1-p)*.25-1/m.e)<1e-14
print('heterogeneous weighted fraction at least %.10g below %.10g'%(p,3/(rate*lo)))
# For an instrumental detuning scan with fixed total ordinary variance,
# cusp attenuation in the rapid reference limit equals exp(-2*pi*df*t*alpha).
print('differential 7.15 mHz, 15 s, illustrative full-share quarter-turn factor %.10g'%m.exp(-2*m.pi*.00715*15))
