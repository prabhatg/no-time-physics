"""Weak gravity differential photon frequency of matched end states."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from math import pi, sin, cos

T=.5
K=2.860593306*pi
def measure(k):
    # Rows u=ds, r=dR, b=dtheta, u', r', b', ray mode, ray derivative, integral
    # ray satisfies y''+k²y=b, so y'(T) integrates cosine*b.
    A=np.zeros((9,9))
    A[:3,3:6]=np.eye(3)
    A[3,[0,1]]=-(k*k+2),-2
    A[4,[0,1,5]]=-2,-(k*k+4),4
    A[5,[2,4]]=-k*k,-4
    A[6,7]=A[7,2]=A[8,2]=1
    A[7,6]=-k*k
    n0=4*np.eye(9)[1]+np.eye(9)[5]
    assert np.allclose(n0@A,-k*k*np.eye(9)[2],atol=1e-14,rtol=0)
    u,r,b,du,dr,db,y,dy,J=expm(A*T)[:,[0,3,4]]
    n=4*r+db
    return np.stack((n,b,2*n+6*db,2*(dy-J)))

def audit(k,q):
    # Independent coordinates with conserved charge, photon integral by parts
    def rhs(t,z):
        s,v,r,w,b,n,D,C=z
        return (v,-(k*k+2)*s-2*r,w,-(k*k+20)*r-2*s+4*n,n-4*r,-k*k*b,
                2*n*sin(k*(T-t))/k,2*b*(cos(k*(T-t))-1))
    z=solve_ivp(rhs,(0,T),(q[0],q[1],0,q[2],0,0,0,0),rtol=3e-13,atol=3e-15,method='DOP853')
    assert z.success
    s,v,r,w,b,n,D,C=z.y[:,-1]
    assert abs(C-D)<1e-10
    return np.array([n,b,8*n-24*r,D])

M=measure(K)
a,b=M[:2]
q=np.cross(a,b)
q/=np.linalg.norm(q)
print("terminal rows (n,b,E+3P,ray) at primary k, then unit preparation (u,u',r')")
def row(v): print(' '.join(f'{x:+.11f}' if abs(x)>1e-12 else '0' for x in v))
for x in [*M,q]:row(x)
print('singular values of two terminal constraints')
row(np.linalg.svd(M[:2],compute_uv=False))
n,b,F,D=M@q
assert abs(n)<1e-10 and abs(b)<1e-10 and abs(F)>1e-6 and abs(D)>1e-8
print('k/pi, multiplier, n, b, E+3P, ray')
for k in (K,2*pi,4*pi,6*pi):
    op=measure(k)
    for x in [*np.eye(3),q,-q,0*q]:
        assert max(abs(op@x-audit(k,x)))<1e-10
    for sign in (1,-1,0):
        row([k/pi,sign,*(op@(sign*q))])
print('conservation and independent quadratures agree to 1e-10')
