"""Independent visible phase test. Synthetic constant slabs. Units of 0369."""
import numpy as np
from numpy import pi
from scipy.linalg import expm_frechet
from numpy.polynomial.legendre import leggauss
L=40.
D=np.diag([1.,-1.,1.,1.])
light=np.array([[1.,1.],[1.,-1.],[0.,0.],[0.,0.]])/np.sqrt(2)

def dagger(U):
    return U.conj().swapaxes(-1,-2)

def gen(w,m,k):
    w=np.atleast_1d(w)
    K=np.zeros((len(w),4,4),complex)
    Q=K.copy()
    K[:,1,2]=k
    K[:,2,1]=-k
    if m:
        K[:,3,:2]=m*np.array([.1,.05])
        K[:,:2,3]=-m*np.array([.1,.05])
        K[:,3,3]=-1j*m*m/(2*w)
        Q[:,3,3]=1j*m*m/(2*w*w)
    else:
        Q[:,:2,:2]=.5j*np.outer([.2,.1],[.2,.1])
        K+=Q*w[:,None,None]
    return L*K,L*Q

def pair(U,dU):
    A=D@U@D
    return A@U,A@dU+(D@dU@D)@U

def solve(w,m,k=1e-4):
    K,Q=gen(w,m,k)
    a,V=np.linalg.eigh(-1j*K)
    B=dagger(V)
    U=(V*np.exp(1j*a[:,None,:]))@B
    i,j=a[:,:,None],a[:,None,:]
    loewner=np.exp(.5j*(i+j))*np.sinc((i-j)/(2*pi))
    return pair(U,V@((B@Q@V)*loewner)@B)

def slope(U,dU):
    return np.trace(np.linalg.solve(U[...,:2,:2],dU[...,:2,:2]),axis1=-2,axis2=-1).imag

def decomposition(w,m):
    v=m*m/(2*w)
    c=m*np.sqrt(.05)/2
    r=np.hypot(v,2*c)
    e=2*c*c/(r*(r+v))
    de=2*v*c*c/(w*r**3)
    z=np.exp(-1j*L*r)
    dz=1j*L*v*v/(w*r)*z
    t=z-1
    P=(1+e*t)**2+.6*e*(1-e)*t*t
    Pe=2*(1+e*t)*t+.6*(1-2*e)*t*t
    Pz=2*(1+e*t)*e+1.2*e*(1-e)*t
    return np.array([2*L*v*e/w,(Pe*de/P).imag,(Pz*dz/P).imag])

def printrow(*xs):
    print(' '.join('%.8f'%x for x in xs))

# Local spectrum from 0370 kept fixed. Coordinate pump versus local lock.
for p in [0,16,20]:
    a=next((float(t[4]) for t in map(str.split,open('balance.log')) if t[:2]==[str(p),'8']),0.)
    v=.3
    N=1-1e-4*(1+2*a*v*v/(1-v*v)**2)
    for lock in [1,0]:
        w=pi if lock else pi/N
        q,dq=solve(w,30)
        K,Q=gen(w,30,1e-4)
        U,der=pair(*expm_frechet(K[0],Q[0]))
        assert np.max(abs(U-q[0]))<1e-8 and abs(slope(U,der)-slope(q,dq)[0])<1e-7
        assert np.max(abs(U.conj().T@U-np.eye(4)))<1e-9
        weights=abs(U@light)**2
        print(p,'local' if lock else 'remote','frequency local_slope contrast')
        printrow(w,slope(U,der),weights[1,0]-weights[1,1])
