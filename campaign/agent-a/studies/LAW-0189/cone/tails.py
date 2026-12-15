"""Real-time response from Lehmann weights. No inverse fit."""
import numpy as np
from numpy.polynomial.legendre import leggauss
A=151/150
R=np.array([2,4,6,8])
def fmt(seq):return ' '.join('%.8g'%x for x in seq)
def face(n):
    p=2*np.pi*np.arange(n)/n
    x=(2+np.cos(p))/3
    u=x[:,None]*x[None,:]
    f=np.zeros((n,2))
    for i,h in enumerate(x):
        B=h*u
        E=np.arccosh(3*A/B-2);Z=2/(B*np.sinh(E))
        f[i]=Z.mean(),(Z*E).mean()
    c=np.cos(np.outer(R,p))/n
    w=c@f
    assert (w[:,:2]>0).all()
    print('face',n,'W0',fmt(w[:,0]),'ZE',fmt(w[:,1]))
    print('pair slope',fmt(4*w[:,0]*w[:,1]))
def photon(n):
    # Positive Fourier coefficient of the resolvent in the rapidity integral.
    k=2*np.pi*np.arange(n)/n
    y=1-np.cos(k)
    p=y[:,None]+y[None,:]
    z,w=leggauss(n)
    out=np.zeros(4)
    for t,a in zip(10*(z+1),10*w):
        d=1+p+np.cosh(t)
        h=np.sqrt(d*d-1)
        out+=np.array([(2*p*(d+h)**(-2*r)/h).mean() for r in R])*2*a
    assert min(out)>0
    print('photon slope',n,fmt(out))
def retarded(n):
    # W(t,x) sampled directly for t=1. No high-precision claim for responses below 1e-13.
    k=2*np.pi*np.arange(n)/n
    q=1-np.cos(k)
    r=q[:,None]+q[None,:]
    x=1-q/3
    u=x[:,None]*x[None,:]
    f=np.zeros(n,complex);g=np.zeros(n)
    for i,h in enumerate(x):
        B=h*u
        E=np.arccosh(3*A/B-2)
        f[i]=(2*np.exp(-1j*E)/(B*np.sinh(E))).mean()
        Ef=np.arccosh(1+q[i]+r)
        g[i]=(2*r*np.sin(2*Ef)/np.where(Ef==0,1,np.sinh(Ef))).mean()
    W=np.cos(np.outer(R,k))@f/n
    Y=np.cos(np.outer(2*R,k))@g/n
    print('retarded t=1',n,'pair',fmt(-2*(W**2).imag),'photon',fmt(Y))
for m in (48,96,192):
    face(m)
    photon(m)
    retarded(m)
