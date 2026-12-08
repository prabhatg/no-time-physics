import numpy as np
from base import *
from fractions import Fraction as F
def matter():
    return {r["material"]:np.arctan2(float(r["sin"]),float(r["cos"])) for r in load(ROOT/"T28_calibration.csv") if r["material"] in "AB"}
def gradient():return float(F(load(ROOT/"G95_fitted.csv")[0]["beta"]))/16
def ramsey(theta,dphi,steps):
    # Supported arms are identical independent 16-site rings in uniform, different potentials.
    pol=np.ones((2,16),complex)/np.sqrt(32); x=pol.copy();y=pol.copy()
    wt=1.3*theta
    c,s=np.cos(theta),np.sin(theta)
    def evolve(z):
        a,b=z
        return np.stack((np.roll(c*a-1j*s*b,1),np.roll(c*b-1j*s*a,-1)))
    for _ in range(steps):
        x=evolve(x);y=np.exp(-1j*wt*dphi)*evolve(y)
    px=np.sum(abs(x+y)**2)/4;py=np.sum(abs(x+1j*y)**2)/4
    z=complex(2*px-1,2*py-1)
    return px,py,np.angle(z),abs(z)
def inertial(theta,k):
    c,s=np.cos(theta),np.sin(theta)
    U=np.diag(np.exp(np.array([-1j*k,1j*k])))@np.array([[c,-1j*s],[-1j*s,c]])
    val,vec=np.linalg.eig(U); p=vec[:,np.argmin(val.imag)];p=p/np.linalg.norm(p)
    out=U@p
    return abs(out[0])**2,abs(out[1])**2
