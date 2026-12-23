"""Finite spectral aliases and independent time and spatial tests."""
import numpy as np
# Integer labels, frequencies differing by integer turns per label.
p=np.array([-2.,-1.,1.,2.])
w=np.array([.1,.2,.3,.4])
def tag(c,t,x):
    return np.sqrt(w)*np.exp(1j*(c*abs(p)*t+p*x))
def dist(x,y):return np.linalg.norm(x-y*np.vdot(y,x))
v=np.array([tag(1,t,x) for t in range(-3,4) for x in range(-3,4)])
u=np.array([tag(1+2*np.pi,t,x) for t in range(-3,4) for x in range(-3,4)])
err=np.max(abs(v@v.conj().T-u@u.conj().T))
assert err<1e-12
print('49 inputs Gram max error below 1e-12')
for t,x in [(.5,0),(0,.5),(.5,.5)]:
    print('time',t,'space',x,'ray distance %.9f'%dist(tag(1,t,x),tag(1+2*np.pi,t,x)))
# Spatial alias only, units c2 smaller.
def second(t,x):return tag(1,t,(1+2*np.pi)*x)
assert np.max(abs(v-np.array([second(t,x) for t in range(-3,4) for x in range(-3,4)])))<1e-12
for t,x in [(.5,0),(0,.5),(.5,.5)]:
    print('spatial alias time',t,'space',x,'ray distance %.9f'%dist(tag(1,t,x),second(t,x)))
# Four-mode translations on a compact, sampled system have exact periods.
# This example only attacks finite observations.
