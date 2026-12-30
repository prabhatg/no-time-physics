"""Independent conditional checks against Cs lattice-interference summaries."""
from math import exp, sqrt, log, pi, hypot, sin, ceil, asin
from statistics import NormalDist
h=6.62607015e-34
hb=h/(2*pi)
F=2.207e-25*9.8
P=F*299792458/2
J=sqrt(pi*P/(3*hb))/log(2)
z=NormalDist().inv_cdf(.975)
print('Outgoing W %.9g marks/s %.9g'%(P,J))
def comparison(name,d,t,c,c0):
    raw=F*d/hb
    w=.9*raw
    phi=asin(w/J)
    loss=2*J*sin(phi/2)**2
    dmax=log(c0/c)/t
    rate=(w*w+dmax*dmax)/(2*dmax)
    fmax=sqrt(dmax*(2*J-dmax))/raw
    assert abs(hypot(J-loss,w)/J-1)<1e-12
    assert dmax<J
    print('%s: fgrav Hz %.9g, loss >= %.9g/s, max C %.9g at %.6g s, assumed C %.8g, Dmax %.7g/s, need J >= %.9g/s, K>=%d, phase fraction <=%.6g'%
          (name,raw/(2*pi),loss,c0*exp(-loss*t),t,c,dmax,rate,ceil((rate/J)**2),fmax))
    return loss
T=8.4-z*.4
d=3.9e-6
for C0 in (1,.5):
    loss=comparison('Xu C0=%.1f'%C0,d,T,.5/exp(1),C0)
    upper=log(C0*2*exp(1))/loss
    print('Xu fit ceiling %.7g s, z %.6g, conditional log LR %.6g'%(upper,(8.4-upper)/.4,.5*((8.4-upper)/.4)**2))
print('Xu phase response at 12.7 kHz',12700*h/(F*d))
# Panda long-hold fit amplitudes are positive. No ordinary Gaussian significance.
for t,c,s in ((30,.0436,.0146),(60,.0421,.0158),(70,.0286,.0100)):
    comparison('Panda central',1.9e-6,t,c,1)
    print('illustrative isotropic quadrature Rayleigh tail %.7g'%exp(-.5*(c/s)**2))
comparison('Panda 70 s near-noise-floor stress only',1.9e-6,70,.001,1)
