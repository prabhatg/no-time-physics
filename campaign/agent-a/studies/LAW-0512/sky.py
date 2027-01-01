"""Conditional return bound, ladder checks and FIRAS color. All inputs embedded."""
from math import pi,exp,sqrt,log,cos,sin,hypot
from scipy.optimize import brentq
from scipy.stats import norm
import numpy as np
from scipy.linalg import expm
z=norm.isf(.025/24)
target=z+norm.ppf(.90)
def score(label,obs,model,rival,sd):
    diff=abs(model-rival)
    power=norm.sf(z-diff/sd)+norm.cdf(-z-diff/sd)
    print(label,'z %.7f LLratio %.7g designSE %.8g power %.8g'%(
        (obs-model)/sd,((obs-rival)**2-(obs-model)**2)/(2*sd**2),diff/target,power))
# arXiv 2510.23823 Table 4 and abstract; arXiv 2601.00650 Tables and Eq.14.
L,eL=72.30,.57
R,eR=69.52,.42
for name,v,s in [('base',73.499,.809),('noCep',72.509,1.296),('noIa',73.434,1.795),('noTRGB_SBF',73.526,.878)]:
    print(name,v,s,'rung shift %.4f'%(v-73.499))
    assert abs(v-73.499)<L-R
for name,v,s in [('adjusted',L,eL),('local_LCDM',67.61,.96),('pure_local',71.03,.69),
                 ('CMB_SHF',69.07,.44),('CMB',67.24,.35),('BAO',68.51,.58)]:
    print(name,v,s,'relative %.8f'%(v/R))
print('independent %.8f adjusted %.8f flux %.8f'%(72.73/69.37,L/R,(L/R)**2))
a=sqrt(3)
def P(x,d=None):
    if d is None: d=x
    return (1+2*exp(-1.5*x)*cos(a*d/2))/3
def peak(y):
    return sqrt((1+exp(-a*(2*y-pi/3)))/(1+2*exp(-a*y)*cos(y)))
def D(y):
    return (exp(a*(y-pi/3))*(a*cos(y)+sin(y))
            +exp(-a*y)*(-a*cos(y)+sin(y))-a)
star=brentq(D,pi/2,2*pi/3)
maxR=peak(star)
fixed=sqrt((1+exp(-5*pi/a))/(1-exp(-2*pi/a)))
x0=2*star/a
x1=2*(star-pi/3)/a
assert abs(sqrt(P(x0+x1,x0-x1)/P(x0))-maxR)<1e-12
assert 1.01654<maxR<1.01655
print('one sense %.9f either %.9f angle %.10f first %.8g second %.8g'%(fixed,maxR,star,x0,x1))
U=np.roll(np.eye(3),1,axis=0)
I=np.eye(3)
def flow(d,sign):
    return expm(d*((U if sign==1 else U.T)-I))
assert abs((flow(x1,-1)@flow(x0,1))[0,0]/flow(x0,1)[0,0]-maxR**2)<1e-13
for x in (0,.013,1,2,3,7):
    for b in (0,.3,1.1,3,12):
        for s in (-1,1):
            num=flow(b,s)@flow(x,1)
            assert abs(num[0,0]-P(x+b,x+s*b))<1e-14
            assert num[0,0]<=maxR**2*P(x)+1e-14
print('distinct paths same total depth 2 %.9f'%sqrt(P(2,0)/P(2)))
for h0 in [1.,fixed,maxR]:
    # Orthogonal profile residual for independent Gaussian summary means.
    score('profile-vs-saturated',L,h0*R,L,hypot(eL,h0*eR))
# Planck 1807.06209 Plik combined CMB plus lensing. Additional forward channel per optical depth.
tau,etau=.0544,.0073
amp=P(tau)
ep=abs((P(tau+1e-6)-P(tau-1e-6))/2e-6)*etau
print('CMB predicted %.9g SE %.8g same-depth symmetric %.9g'%(amp,ep,P(tau,0)))
# https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt
# rows nearest 5 and 15 cm^-1. Intensities MJy/sr, uncertainties kJy/sr.
nu1,I1,s1=4.99,381.493,18
nu2,I2,s2=14.97,49.223,19
assert abs(nu2-3*nu1)<1e-14
c=299792458.
h=6.62607015e-34
k=1.380649e-23
freq=nu1*100*c
def color(low,high):
    w=(sqrt(108*low/high-3)-1)/2
    return h*freq/(k*log(w)),low*1e-20*c*c*(w-1)/(2*h*freq**3)
T,A=color(I1,I2)
d1=(color(I1+s1/1000,I2)[1]-color(I1-s1/1000,I2)[1])/2
d2=(color(I1,I2+s2/1000)[1]-color(I1,I2-s2/1000)[1])/2
print('T K %.8g grey %.10g nominal SE %.8g worst linear %.8g'%(T,A,hypot(d1,d2),abs(d1)+abs(d2)))
assert abs(A-1)<.001
for e in [hypot(d1,d2),.01]:
    score('grey-vs-transparent',A,amp,1.,hypot(e,ep))
