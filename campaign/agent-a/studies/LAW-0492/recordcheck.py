"""Independent record and momentum check, SI. Illustrations are not data."""
from math import pi, exp, expm1, log, sin, sqrt, fsum
h=6.62607015e-34
hb=h/(2*pi)
c=299792458.
m=2.207e-25
F=m*9.8
P=c*F/2
C=sqrt(pi*P/(3*hb))
b=log(2)
J=C/b
beta=sqrt(pi/(12*hb*P))
assert abs(2*beta*P/C-1)<1e-14
print('F %.10g N, P %.10g W, C %.10g nats/s, Jmax %.10g /s'%(F,P,C,J))
print('signal-flux temperature %.9g K, energy per mark at cap %.9g J'%(1/(beta*1.380649e-23),P/J))
# Half-occupied disjoint Poisson bins. Distinguish a classical transmitted record from detector randomness.
dt=b/C
p=1-exp(-C*dt)
assert abs((-p*log(p)-(1-p)*log(1-p))/dt/C-1)<1e-14
for d in (1e-6,10e-6,80e-6):
    eps=2*d/(c*beta*hb)
    W=F*d/hb
    assert abs(W/(C*eps/2)-1)<1e-14 and eps<=.002
    D=.9*W
    low=D**2/(J+sqrt((J-D)*(J+D)))
    print('illustrative d %.5g m epsilon %.5g disk min %.9g /s'%(d,eps,low))
# Coherent single-frequency input, elastic mirror. No independent transmitted records.
for f in (1e9,1e6,1e3):
    d=1e-5
    rate=P/(h*f)
    q=2*h*f/c
    phase=q*d/hb
    assert abs(rate*q/F-1)<1e-14
    print('silent f %.7g Hz flux %.9g /s normalized response %.12g Gamma %.9g /s'%(f,rate,sin(phase)/phase,rate*2*sin(phase/2)**2))
# Joint bosonic bound, K=1. Upper integral by monotone rectangles and two analytic remainders.
a,l=.2,2.5
for n in (25000,50000,100000):
    step=50/n
    head=step*(1+log((1+a*step)/(a*step)))
    tail=exp(-50*a)/(a*(1-exp(-50*a)))
    rect=step*fsum(-log(-expm1(-a*x-l*.499*x*x)) for x in (j*step for j in range(1,n)))
    U=a/2+3*(head+rect+tail)/pi**2
    gain=2/(U+sqrt(U*U+4*l*.9**2*b/8))
    print('intervals %d U %.9f lower multiplier %.9f'%(n,U,gain))
    if n>=50000: assert gain>1.23
