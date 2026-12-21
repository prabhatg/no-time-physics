"""Conditional sensitivity translations, using natural-unit benchmarks."""
from math import sqrt,log
from scipy.integrate import quad
import numpy as np
H=67.4*6.582119569e-25/3.0856775814913673e19
hb=6.582119569e-25
m=.938272;k=1e-44
heat=k/m**2
def f(*args):print(*(t if isinstance(t,str) else '%.7g'%t for t in args))
f('clock relative mean rms per second',1.5*heat/hb,heat/hb)
f('clock shot crossover for 1 second',(.0017752*2**16/(heat/hb))**2)
for delta in [1e-6,1e-9]:
    f('separation m, rate per s',delta,k*(delta/1.973269804e-16)**2/hb)
f('alpha k illustrative',3.727*.001*H/3)
# Leading fractional variance of ultra-relativistic massive line.
I=quad(lambda a:1/sqrt(.315*a**-3+.685),.5,1)[0]
for kh in [k,4.293665e-53]:
    f('line k dimensionless integral width',kh,I,sqrt(2*kh*I/(m*1e3*H)))
# A free cold population over a static Hubble time. For comparison include
# Hubble drag in the NR energy equation since z=2.33.
I2=quad(lambda a:a/sqrt(.315*a**-3+.685),1/3.33,1)[0]
f('Hubble, late cold v rms at shared hydrogen rate',sqrt(6*heat/H),sqrt(6*heat/H*I2))
for mass in [1.97327e-12,5.91981e-12]:
    f('mass GeV, kmax static late',mass,1e-6*mass**2*H/6,1e-6*mass**2*H/(6*I2))
# Pooled order record cost: no powers used by the inference
for D in [8,12,16]:
    from scipy.special import beta,gamma
    y=1-3/D
    out=[]
    for e in [32,48,64,88,112,144]:
        M=2.**e
        P=quad(lambda u:u**(D-4)*np.exp(-u**D)*(1-u*M**(-1/D))**3,0,2,epsabs=1e-14)[0]*M**(-y)/beta(D-3,4)
        lead=M**(-y)*gamma(y)/(D*beta(D-3,4))
        out.append([e,log((1+M)/P,2)])
        if D==12:f('log2 M, acceptance, cost-for-1e5, ratio to asymptote',e,P,1e5*(1+M)/P,P/lead)
    f('D, cost exponent limit, last slope, age and gap rates',D,1+y,(out[-1][1]-out[-2][1])/32,1/(2*D-1),2/(2*D+1))
