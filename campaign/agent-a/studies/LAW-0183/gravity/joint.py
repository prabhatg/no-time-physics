import numpy as np
from math import sqrt,pi
from scipy.special import zeta
K=54.93/(4*pi)
D=.05044127687
m=.1
a=1/(6*pi*m)
B=K*D/a
print('K,D,a,B for speed match',K,D,a,B)
for H in [8,32]:
    def speed(b,d):return sqrt(b/(b+d/H))
    c=speed(K,a)
    print('H photon matched-gravity reference-gravity unit-gravity',H,*('%.8f'%q for q in (c,speed(B,D),speed(1/(6*pi),D),speed(1,D))))
    assert abs(c-speed(B,D))<1e-12
# Derive a independently at a small real Euclidean wave number
s=np.linspace(0,1,10001)
p=1e-5
assert abs(np.trapezoid(s*(1-s)/np.sqrt(m*m+p*p*s*(1-s)),s)/pi/a-1)<2e-8
# Scale-free E(H)=constant/H^3 fixes uniform stack dilation force relative to one pair
r=1/(1+16*K)
from scipy.integrate import quad
def stack(t):
    u=np.exp(-2*t)
    a=1-2*r
    y=2*r*r*u/(1-a*u+np.sqrt((1-u)*(1-a*a*u)))
    return t*t*np.log1p(-y)
def pair(t):return t*t*np.log1p(-r*r*np.exp(-2*t))
ratio=quad(stack,0,50,epsabs=1e-14)[0]/quad(pair,0,50,epsabs=1e-14)[0]
print('stack, pairwise sum per gap, fractional deficit','%.9f %.9f %.9f'%(ratio,zeta(3),1-ratio/zeta(3)))
assert abs(ratio-1.1908958)<1e-6 and ratio/zeta(3)<.999
