import numpy as np
from scipy.optimize import brentq
def A(n,d=4): n=n/np.linalg.norm(n); return np.eye(d)-d*np.outer(n,n)
def t3(l,k=1.0,d=4):
    P=[np.r_[-k,0,np.zeros(d-2)],np.r_[k,0,np.zeros(d-2)],np.r_[0,l,np.zeros(d-2)]]
    return np.trace(A(P[1]-P[0],d)@A(P[2]-P[1],d)@A(P[0]-P[2],d))
z=brentq(t3,0.3,1.2)
print("1. Isosceles triangle, vertices (+-k,0),(0,l), massless 3+1 scalar: sign of the connected third moment of (d phi)^2")
print(f"   zero of tr(A12 A23 A31) at l/k = {z:.6f}; sqrt(2 sqrt3 - 3) = {np.sqrt(2*np.sqrt(3)-3):.6f}")
print(f"   sign at l/k=.6: {np.sign(t3(.6)):+.0f}, at .8: {np.sign(t3(.8)):+.0f}, equilateral (l/k=sqrt3): {t3(np.sqrt(3)):.4f}")
t=z**2;print("   A's factor (t^2+6t-3) at that t:",round(t*t+6*t-3,12))
print()
print("2. H = 1 + 2(1-6 xi)(1 - h^2 m^2/4):")
for xi in [0,1/6,1/3]: print(f"   xi={xi:.4f}: H(h m->0)={1+2*(1-6*xi):.3f}")
print("   (A's 2.92 and -0.92 imply h^2 m^2/4 = .04)")
print()
print("3. c_inf: stress .975+-.111 (",round((1-.975)/.111,2),"SE), anomaly .849+-.146 (",round((1-.849)/.146,2),"SE), entropy 1.280+-.463 (",round((1.28-1)/.463,2),"SE)")
