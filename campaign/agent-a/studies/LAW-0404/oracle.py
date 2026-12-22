"""Genzel+ 2017 Table 1 design upper bound, one optical half-light point per galaxy."""
from math import sqrt,pi,log,asinh
import numpy as np
from scipy.special import roots_hermitenorm,iv,kv,ndtr
from scipy.optimize import brentq

# ID, redshift, stellar prior, total baryonic prior (10^11 solar), optical half-light prior
# kpc, uncertainty, i deg, uncertainty, sigma0 model fit km/s (only for tangent control).
rows=[
('COS4_01351',.854,.54,.9,8.6,1.3,75,5,39),
('D3a_6397',1.500,1.2,2.3,5.9,.8,30,5,73),
('GS4_43501',1.613,.41,.75,4.9,.7,62,5,39),
('zC_406690',2.196,.42,1.4,5.5,1,25,12,74),
('zC_400569',2.242,1.2,2.5,4,2,45,10,34),
('D3a_15504',2.383,1.1,2.,6.3,1,34,5,76)]
# Natural units kpc, km/s, 1e11 M_sun. GM_sun = 1.3271244e20 SI nominal
G=1.3271244e20*1e11/3.085677581491367e19/1e6
a0=299792.458*.0674*sqrt(.685)/(2*pi)
x=1.68
thin=x**3/2*(iv(0,x/2)*kv(0,x/2)-iv(1,x/2)*kv(1,x/2))

def denom(y,k):
    return -np.expm1(-np.sqrt(y/k))
def beta(y,k):
    z=np.sqrt(y/k)
    return 1-.5*z*np.exp(-z)/(-np.expm1(-z))
def contrastKL(y,k,u,s):
    # y is acceleration in units a0. For H-generated draw, invert C to get y0
    # giving same synthetic speed. No measured speeds enter.
    target=y/denom(y,k)
    y0=target*denom(y,1.)
    for _ in range(8):
        y0*=np.exp(np.log(target*denom(y0,1.)/y0)/beta(y0,1.))
    assert np.max(abs(np.log(y0/denom(y0,1.)/target)))<1.e-11
    delta=np.log(y0/y)/s
    return u*delta+.5*delta**2+np.log(beta(y0,1.)/beta(y,k))

def divergence(power):
    return power*log(power/.05)+(1-power)*log((1-power)/.95)
def maxpower(d):
    return brentq(lambda p:divergence(p)-d,.05,.99999999) if d<divergence(.99999999) else 1
def calculate(n,shape,sig=.2,show=False):
    nodes,weights=roots_hermitenorm(n)
    weights/=sqrt(2*pi)
    # common log mass amplitude u, log stellar minus gas contrast v, radius noise w.
    u=nodes[:,None,None]
    v=nodes[None,:,None]
    w=nodes[None,None,:]
    W=weights[:,None,None]*weights[None,:,None]*weights[None,None,:]
    s=sig*log(10)/sqrt(2)
    K=0.
    observed=[]
    if show:print('ID ycentral logVgap driftfraction se_mass_radius_C se_kin_C se_combined_C kl_HC')
    for name,z,ms,mb,R,dR,i,di,sigma in rows:
        radius=R*np.exp(w*asinh(dR/R))
        mass=ms*np.exp(s*(u+v))+(mb-ms)*np.exp(s*(u-v))
        y=shape*G*mass/(radius**2*a0)
        k=sqrt(.315*(1+z)**3+.685)
        kl=np.sum(W*contrastKL(y,k,u,s))
        K+=kl
        yc=shape*G*mb/(R**2*a0)
        val=.5*np.log(y*a0*radius/denom(y,1))
        var=np.sum(W*(val-np.sum(W*val))**2)
        true2=yc*R*a0/denom(yc,1)
        drift=3.36*sigma*sigma/true2
        angle=i*pi/180
        vk=(1-drift)/true2*(5/np.sin(angle))**2+((1-drift)*di*pi/180/np.tan(angle))**2+(3.36*sigma*10/true2)**2
        gap=.5*log(denom(yc,1.)/denom(yc,k))
        observed.append(gap**2/(var+vk))
        if show:print(name,*('%.6f'%i for i in [yc,gap,drift,sqrt(var),sqrt(vk),sqrt(var+vk),kl]))
    D=sqrt(sum(observed))
    return K,maxpower(K),ndtr(D-1.959964)+ndtr(-D-1.959964)
print('thin coefficient, a0 and D90',*('%.8f'%i for i in [thin,a0,divergence(.9)]))
for factor in [thin,.5,1.]:
    a=calculate(18,factor,show=(factor==thin))
    b=calculate(26,factor)
    assert max(abs(i-j) for i,j in zip(a,b))<1e-6
    print('shape sumKL size05_maxpower tangent_power',*('%.6f'%i for i in [factor,*b]))

# Optional proxy at the fitted R1/2 instead of H-band prior. Hold those radii
# fixed; this conditions on a mass-model-derived abscissa, hence exploratory only.
rows=[(name,z,ms,mb,r,0.,i,di,sigma) for (name,z,ms,mb,R,dR,i,di,sigma),r
      in zip(rows,[7.3,7.4,4.9,5.5,3.3,6.0])]
print('fixed fitted radii, conditioned sensitivity')
b=calculate(26,thin,show=True)
print('sumKL size05_maxpower tangent_power',*('%.6f'%i for i in b))
