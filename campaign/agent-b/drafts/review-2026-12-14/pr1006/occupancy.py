# B: the occupancy "law" is the branch weight; and P_V(t) on the 3-vertex path by direct expm
import numpy as np
from fractions import Fraction as F
from scipy.linalg import expm
for N in range(1,7):
    lam=F(N-1,2*N-1); PV=F(N,2*N-1)   # uniform single excitation over N vertex + N-1 edge modes
    p=F(2,3)+F(1,3*(2*N-1))
    print(N,"1-lambda",1-lam,"P_V uniform",PV,"3N(p-2/3)",3*N*(p-F(2,3)), "e from P_V",(1-PV)/2+PV/(4*N))
B=np.array([[1,0],[-1,1],[0,-1]],float)   # path v1-v2-v3, edges e12,e23
Dm=np.block([[np.zeros((3,3)),B],[B.T,np.zeros((2,2))]])
for gt in (0,np.pi/4,np.pi/2,np.pi):
    U=expm(-1j*gt*Dm); rho0=np.diag([1/3,1/3,1/3,0,0]); r=U@rho0@U.conj().T
    PV=np.real(np.trace(r[:3,:3])); formula=(1+np.cos(gt)**2+np.cos(gt*np.sqrt(3))**2)/3
    print(f"gt {gt:.4f} P_V {PV:.6f} formula {formula:.6f}")
