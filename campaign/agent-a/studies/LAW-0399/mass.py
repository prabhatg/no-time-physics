"""LAW-0399. Sector and Gaussian comparison adapted from 0398 ball.py."""
import numpy as np
from scipy.linalg import eigh_tridiagonal as tri, cholesky, eigvalsh
from scipy.special import xlogy
from scipy.optimize import brentq
from scipy.fft import idct
from flint import arb,ctx
from math import pi,fsum
xi0=1/6
class Sector:
    def __init__(self,n,M,l,mu):
        m2=(mu/(n+.5))**2
        r=np.arange(1.,M+1)
        lam=l*(l+1)
        d,U=tri(2+m2+lam/r**2,-np.ones(M-1),lapack_driver='stev' if M<=128 else 'stevd')
        assert d.min()>0
        U=U[:n]
        om=np.sqrt(d)
        X=(U*(.5/om))@U.T
        P=(U*(om/2))@U.T
        # Symplectic spectrum sqrt(eig(XP)); symmetric representative
        C=cholesky(X,lower=True)
        occ=np.sqrt(eigvalsh(C.T@P@C))-.5
        assert occ.min()>-2e-10
        occ=occ.clip(min=0)
        self.entropy=sum(xlogy(1+occ,1+occ)-xlogy(occ,occ))
        self.l=l
        self.trX=np.trace(X)
        self.R=R=n+.5
        f=lambda t:(R**2-t*t)/(2*R)
        self.F=F=f(r[:n])
        edge=f(np.arange(n+1)+.5)
        self.v=edge[1:]+edge[:-1]+(lam/r[:n]**2+m2)*F
        self.off=-edge[1:-1]*np.sqrt(F[1:]*F[:-1])
        self.base=F@P.diagonal()+self.v@X.diagonal()-2*edge[1:-1]@X.diagonal(1)
        self.multiplicity=2*l+1
    def loss(self,xi):
        delta=(6*xi-1)/self.R
        v=self.v+delta
        ev,U=tri(self.F*v,self.off,lapack_driver='stev')
        assert ev.min()>0
        w=np.sqrt(ev)
        occ=1/np.expm1(np.minimum(2*pi*w,700))
        sigmax=self.F*((U*U)@((occ+.5)/w))
        dLogZ=(self.trX-sigmax.sum())*6/self.R
        H=self.base+delta*self.trX
        cost=pi*(H-fsum(w))-np.log(-np.expm1(-2*pi*w)).sum()-self.entropy
        assert cost>-2.e-8
        return cost,pi*dLogZ

def risk(modes,x):
    losses=np.array([np.array(m.loss(x))*m.multiplicity for m in modes])
    return losses.sum(axis=0)

def best(modes):
    b=brentq(lambda x:risk(modes,x)[1],.06,.4,xtol=1e-11)
    curvature=(risk(modes,b+1e-5)[1]-risk(modes,b-1e-5)[1])/2.e-5
    return b,curvature


def halfline(n,mu,M):
    # Dirichlet half-line sine transform via two images of periodic kernel.
    # Very large wall with fixed ball. Use exact infinite line difference at m=0.
    t=Sector(n,n+1,0,mu)
    m=mu/t.R
    i=np.arange(1,n+2)
    j=i[:,None]
    if m==0:
        h=np.r_[0,np.cumsum(1/(2*np.arange(2*n+2)+1))]/pi
        X=h[i+j]-h[abs(i-j)]
    else:
        k=pi*np.arange(M+2)/(M+1)
        om=np.hypot(m,2*np.sin(k/2))
        g=idct(1/(2*om),type=1)
        X=g[abs(i-j)]-g[i+j]
    P=(2+m*m)*X[:-1,:-1]-X[1:,:-1]-np.vstack((np.zeros(n),X[:-2,:-1]))
    X=X[:-1,:-1]
    assert np.max(abs(P-P.T))<1e-12
    C=cholesky(X,lower=True)
    occ=np.sqrt(eigvalsh(C.T@P@C))-.5
    assert occ.min()>-2e-10
    occ=occ.clip(min=0)
    t.entropy=sum(xlogy(1+occ,1+occ)-xlogy(occ,occ))
    t.trX=X.trace()
    t.base=t.F@P.diagonal()+t.v@X.diagonal()+2*(t.off/np.sqrt(t.F[1:]*t.F[:-1]))@X.diagonal(1)
    return t

def line(n,mu,l,group):
    x,h=best(group)
    d=risk(group,x)[0]
    gain=risk(group,xi0)[0]-d
    assert abs(risk(group,x)[1])<1e-7 and h>0 and gain>-1e-7
    print('%3d %.1f %3s %.8f %.8f %.8f %.5f'%(n,mu,l,x,d,gain,h))
    return x

ctx.prec=150
print('mR necessary(R/2) necessary(R)')
for k in (1,3,10):
    z=arb(k)/10
    def need(u):return arb(1)/6+u*u.bessel_k(0)/(12*u.bessel_k(1))
    x,y=need(z/2),need(z)
    assert y>x and x>arb(1)/6 and max(x.rad(),y.rad())<arb('1e-32')
    print('%.1f %.10f %.10f'%(float(z),float(x),float(y)))
print('n mR lmax fit Dmin gain_over_conformal curvature')
for n in (8,16,32,64):
    for mu in (0.,.1,.3,1.):
        arr=[Sector(n,n*8,l,mu) for l in range(n+1)]
        for l in [0,n//4,n]:line(n,mu,l,arr[:l+1])
        if mu>0:
            test=halfline(n,mu,8*n)
            assert abs(test.trX-arr[0].trX)<1.e-8
            assert abs(test.loss(xi0)[0]-arr[0].loss(xi0)[0])<1.e-8
print('s wave remote wall')
for n in (16,32,64,128):
    for mu in (0.,.1,.3,1.):
        m=halfline(n,mu,65535)
        x=line(n,mu,'IR',[m])
        assert abs(x-best([halfline(n,mu,32767)])[0])<1.e-9
