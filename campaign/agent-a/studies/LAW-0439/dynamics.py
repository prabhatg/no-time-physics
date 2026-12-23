"""Normalized calibrated two-body map, G M = c = reduced mass = 1."""
import numpy as np
from math import sqrt
def ang(x,p):return x[0]*p[1]-x[1]*p[0]
def run(d,rev=False):
    x=np.array([18.,0.]); p=np.array([0.,sqrt(1.4/18)])
    def energy(x,p):return .5*p@p-1/np.linalg.norm(x)
    E0=energy(x,p); H0=ang(x,p)
    loss=time=0.;err=torque=0.
    for i in range(6000):
        r=np.linalg.norm(x); h=r**(1-d)
        y=x+h*p
        for j in range(8):
            R=np.linalg.norm(y)
            slope=1/(r*R) if rev else 1/r**2
            w=p-h*slope*(x+y)/(r+R)
            Y=x+h*(p+w)/2
            if np.linalg.norm(Y-y)<1e-14: break
            y=Y
        assert np.linalg.norm(Y-y)<1e-12
        x,p=Y,w
        loss+=0 if rev else (np.linalg.norm(Y)-r)**2/(r*r*np.linalg.norm(Y))
        time+=h
        err=max(err,abs(energy(x,p)-E0+loss))
        torque=max(torque,abs(ang(x,p)-H0))
    print(d,rev,'time, exported, residual and angular error within tolerance',time,loss,err<1e-12,torque<1e-11)
    assert err<1e-12 and torque<1e-11 and (rev or loss>0.)
for d in (2,3):
    run(d);run(d,True)
