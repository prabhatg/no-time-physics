"""Complex local SU(2) link operators, reconstructed through axis-angle exponentiation."""
from common import read
import numpy as np,math
from scipy.linalg import expm
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
def matrices():
    lut={'0':I}
    for r in read('T47_loop_calibration.csv'):
        s=np.array([float(r[col]) for col in ('qx','qy','qz')]); norm=np.linalg.norm(s)
        angle=math.atan2(norm,float(r['base_trace_half']))
        h=sum(x*g for x,g in zip(s,(X,Y,Z)))/norm
        gate=expm(-1j*angle*h);lut[r['loop']]=gate;lut[r['loop'].lower()]=gate.conj().T
    return lut
