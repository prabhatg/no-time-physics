"""Staggered stress of a native wave and obstruction to an interacting charge."""
import numpy as np
from exchange import out
from math import pi
rng=np.random.default_rng(461)
def band(k,m2):
    return 4*np.arcsin(.5*np.sqrt(np.sum(np.sin(k/2)**2,axis=-1)+m2/4))
def D(p):
    a=np.array([.5,1,1,1])
    return 2*np.sin(p*a/2)/a
for m2 in [0.,2.,3.9]:
    for i in range(300):
        x,y=rng.uniform(-pi,pi,(2,3))
        p=np.r_[-band(x,m2),x]
        q=np.r_[(-1)**i*band(y,m2),y]
        r=D(p-q)*np.array([-1.,1,1,1])
        assert abs(D(p+q)@r)<1e-12
        current=D(2*p)*np.array([-1.,1,1,1])/2
        vg=np.sin(x)/(2*np.sin(.5*band(x,m2)))
        assert np.allclose(current[1:]/current[0],vg)
    out('m2 tested',m2,300)
def dx(f):return (np.roll(f,-1)-np.roll(f,1))/2
def K(f):return 4*f-np.roll(f,1)-np.roll(f,-1) # m²=2
def advance(x,y,g):return 2*y-x-.25*(K(y)+g*y**3)
def P(x,y):return -2*(y@dx(x))
def energy(x,y):return .5*(4*np.sum((x-y)**2)+x@K(y))
x,y=rng.normal(size=(2,16))
E=energy(x,y)
j=P(x,y)
for _ in range(500):
    z=advance(x,y,0.)
    assert abs(energy(y,z)-E)<1e-10 and abs(P(y,z)-j)<1e-10
    assert abs(2*np.sum(y*y-z*x)-E)<1e-10
    x,y=y,z
print('free conservation: 500 steps')
def flow(delta,g):
    y=np.cos(np.arange(4)*pi/2+delta)
    x=.5*y
    x0=x.copy()
    y0=y.copy()
    start=P(x,y)
    for _ in range(6):
        z=advance(x,y,g)
        assert abs(P(y,z)-P(x,y)-g*.5*(y**3@dx(y)))<1e-13
        x,y=y,z
    if g==0:assert np.linalg.norm(x-x0)+np.linalg.norm(y-y0)<1e-13
    return P(x,y)-start
for d in [pi/8,-pi/8,pi/16,0]:
    flow(d,0.)
    for g in [.01,.001,.0001]:
        w=(flow(d,g)-flow(d,-g))/(2*g)
        v=(flow(d,g)-flow(-d,g))/(2*g)
        if d:out('phase/pi g centered one_sided',d/pi,g,w,v)
        assert abs(w+9/16*np.sin(4*d))<2*g**2
        if not d:assert abs(v)<1e-12
