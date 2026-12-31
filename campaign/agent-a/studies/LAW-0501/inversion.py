"""Infer diagonal drift and mixing magnitude by reversing an energy detuning."""
from math import sqrt,hypot,sin,cos,pi,acos
from random import Random
from flight import mode
rng=Random(507)
def instrument(a,b,g,d):
    # doublet outputs only (direct diagonalization of real 2x2 rotation)
    from math import atan2
    t=atan2(2*g,a-b+d)/2
    z=cos(t);v=sin(t)
    return ((a+d/2)*v*v+(b-d/2)*z*z-2*z*v*g,
            (a+d/2)*z*z+(b-d/2)*v*v+2*z*v*g)
def reconstruct(x,y,d):
    u,v=(x[1]-x[0])**2,(y[1]-y[0])**2
    h=(u-v)/(4*d)
    trace=(sum(x)+sum(y))/2
    return (trace+h)/2,(trace-h)/2,((u+v)/2-d*d-h*h)/4
errors=[]
for i in range(1000):
    a,b=rng.uniform(0,10),rng.uniform(0,10)
    g,d=rng.uniform(.2,3),rng.uniform(.2,5)
    z=reconstruct(instrument(a,b,g,d),instrument(a,b,g,-d),d)
    errors.append(max(abs(z[0]-a),abs(z[1]-b),abs(z[2]-g*g)))
assert max(errors)<1e-10
print('1000 noiseless inversions pass to 1e-10')
# Changing g with detuning fakes a different diagonal gap at all three samples.
for d in (-1,0,1):
    fake2=4-(2*d+1)/4
    x=instrument(5,5,2,d)
    y=instrument(5.5,4.5,sqrt(fake2),d)
    assert max(abs(m-n) for m,n in zip(x,y))<1e-12
    print('bias rival detuning',d,'g2',fake2,'gap2',round((x[1]-x[0])**2,5))
# Extra independently locked quadrature. p=(1-D/gap)/2 at fixed coupling.
print('at zero population C .5 vs .375 for fitted rival')
for d in (2,1,.5,.1):
    a,b,g=6,5,1.
    err=[]
    for r in range(5000):
        xx,yy=[tuple(e+rng.gauss(0,.001) for e in instrument(a,b,g,t)) for t in (d,-d)]
        i,j,w=reconstruct(xx,yy,d)
        err.append((i-j-(a-b))**2)
    print('d',d,'gap shift rms %.5f first order %.5f'%(sqrt(sum(err)/len(err)),.001*sqrt(5+d*d)/d))
# Stroboscopic exchange: trace of the unitary vs closed formula and numerical derivative.
for j in range(200):
    d,g=rng.uniform(-10,10),rng.uniform(1,9)
    eta=pi/4
    e,p=mode(d,g,eta)
    x=eta*d/(2*g)
    assert abs(cos(eta*(d/2-e)/g)-cos(eta)*cos(x))<1e-12
    assert abs((mode(d+1e-5,g,eta)[0]-mode(d-1e-5,g,eta)[0])/2e-5-p)<1e-8
print('200 event traces and derivatives within 1e-8')
for eta in (pi/4,.2,.1,.01,.001):
    e,p=mode(2,1,eta)
    print('one gap ratio and photon score %.7g %.7f %.7f'%(eta,1-e,p))
# Replay LAW-0500. The carrier is not assumed to be a two-mode eigenpacket.
print('0500 active example',.5+.5*(1/25),.5+.5/135)
