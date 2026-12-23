"""Wave transfer, observed summary conversion and prospective sensitivity."""
from memory import C,delta
from math import pi,log,sqrt,exp
from scipy.integrate import quad
from scipy.stats import norm
import numpy as np
hbar=6.582119569e-16 # eV s
c=299792458
Mpc=3.085677581491367e22
a=sqrt(4*log(3))*1.616255e-35
h=a/(c*sqrt(6))
b=C/(2*sqrt(2))
A=2*b*sqrt(h/hbar)
print('grain, time, b, A2.5 eV^-0.5',a,h,b,A)
print('phase-only 95th endpoint, predicted over endpoint, h ceiling ratio',1.5e-15,A/1.5e-15,(1.5e-15/A)**2)
def X(D,f):
    return b*(D*Mpc/c)*(2*pi*f)**1.5*sqrt(h)
for D in (40,400):
    for f in (30,100,300,1000):
        x=X(D,f)
        u=delta(2*pi*f*h)
        # Stable complex evaluation of 1/sqrt(1+u)-1
        m=np.sqrt(1+u)
        d=-(2*pi*f*D*Mpc/c)*u/(m*(1+m))
        assert abs(d/x-(-1+1j))<1.e-7
        print('D f X amplitude delay_s',D,f,x,exp(-x),-1.5*x/(2*pi*f))
    r=X(D,50)-2*X(D,100)+X(D,150)
    print('second difference, per bin SD for 99% power at 1% size',-r,r/(2*norm.ppf(.99)*sqrt(6)))
for z in (.01,.1,.5,1.):
    H=lambda y:sqrt(.315*(1+y)**3+.685)
    Dl=(1+z)*c/67400*quad(lambda y:1/H(y),0,z)[0]
    D=c/67400*quad(lambda y:sqrt(1+y)/H(y),0,z)[0]
    print('redshift, DL, effective D Mpc, 100Hz X',z,Dl,D,X(D,100))
for f in (1e-8,100,1000):
    om=2*pi*f*h
    N=2*pi/sqrt(6*om)
    print('f velocity shift N span_m X_400Mpc',f,1.5*b*sqrt(om),N,N*a,X(400,f))
# Fixed source toy forecast. Include constant gain, phase, time and Newtonian chirp phase.
f=np.geomspace(25,350,120)
x=X(400,f)
def projected(v,cols):
    M=np.column_stack(cols)
    return v-M@np.linalg.lstsq(M,v,rcond=None)[0]
one=np.ones_like(f)
for gain in ([one],[one,np.log(f/100)],[one,(f/100)**1.5]):
    m=projected(x,gain)
    p=projected(x,[one,f/100,(f/100)**(-5/3)])
    info=np.mean(m*m+p*p)
    print('gain columns, projected Fisher per SNR squared, required SNR',len(gain),info,2*norm.ppf(.99)/sqrt(info))
