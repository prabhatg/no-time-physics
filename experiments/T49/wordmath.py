"""Real quaternion compositions reconstructed from the T47 measured calibration."""
import numpy as np
from common import read
def unit():
    return np.array([1.,0,0,0])
def conjugate(q):
    return q*np.array([1,-1,-1,-1])
def product(p,q):
    return np.r_[p[0]*q[0]-p[1:]@q[1:],p[0]*q[1:]+q[0]*p[1:]+np.cross(p[1:],q[1:])]
def frames():
    out={'0':unit()}
    for r in read('T47_loop_calibration.csv'):
        q=np.array([float(r[k]) for k in ['base_trace_half','qx','qy','qz']]);q/=np.linalg.norm(q)
        out[r['loop']]=q;out[r['loop'].lower()]=conjugate(q)
    return out
def chain(word):
    q=unit();lut=frames()
    for step in word:q=product(lut[step],q)
    return q
