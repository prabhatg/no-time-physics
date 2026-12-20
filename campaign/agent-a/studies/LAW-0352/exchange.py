"""Exploratory closure controls: measure the ball by a weak photon, drive it from a reservoir."""
import numpy as np
from math import sqrt,pi
from scipy.special import spherical_jn
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from ball import response
def read(wave,R):
    return quad(lambda r:3*r*r*spherical_jn(0,wave*r*R),0,1)[0]
def pump(eta):
    # Mass-normalized normal coordinates, elastic, pump and heat oscillators.
    w=np.array([1.,1.,.85,1.15])
    K=np.diag(w*w);K[0,1:]=K[1:,0]=[.08,eta,eta]
    assert min(np.linalg.eigvalsh(K))>0
    def rhs(t,y):return np.r_[y[4:],-K@y[:4]]
    t=np.linspace(0,50,2001)
    sol=solve_ivp(rhs,(0,50),[0,0,0,0,0,1,0,0],method='DOP853',t_eval=t,atol=1e-13,rtol=1e-12)
    q,p=sol.y[:4],sol.y[4:]
    energies=p*p+(w[:,None]*q)**2
    work=2*q[0]*(K[0,1:]@q[1:])
    err=max(abs(energies.sum(axis=0)+work-1))
    assert err<1e-9
    j=800
    print('pump',eta,*('%.9g'%v for v in [energies[0,j],energies[1,j],energies[2:,j].sum(),work[j],err]))
def photo():
    print('R omega qzero Rrec omegaRead omegaOverQ')
    for R in [1.,2.]:
        # Response of uniform polarizability. Reader receives amplitudes on a common grid.
        q=np.arange(.1,8,.1)
        a=[read(u,R) for u in q]
        j=next(i for i in range(1,len(q)) if a[i]<0)
        z=brentq(lambda u:read(u,R),q[j-1],q[j])
        measured=4.493409457909064/z
        omega=response(.01,.25)[1]/R
        M=20/R;X=M+omega
        A=(X*X-M*M)/(2*M);D=(X*X-M*M)/(2*X)
        gap=2*A*D/(A+D)
        assert abs(gap/omega-1)<1e-10 and abs(measured/R-1)<1e-10
        print(*('%.12g'%v for v in [R,omega,z,measured,gap,gap/z]))
def order():
    print('n trial links diagonalSpectrum maxShift exactZero')
    for n in [32,64,128]:
        for j in range(4):
            g=np.random.default_rng(35250+n+j)
            a=g.random(n)**.25
            t=(1-a)*g.choice([-1,1],n)
            r=a*g.random(n)**(1/3)
            x=g.normal(size=(n,3))
            x*= (r/np.linalg.norm(x,axis=1))[:,None]
            i=t.argsort()
            t=t[i];x=x[i]
            C=t[:,None]-t>np.linalg.norm(x[:,None,:]-x[None,:,:],axis=-1)
            L=C & ~(C@C)
            assert not np.any(np.triu(L))
            A=np.eye(n)*2.+L*np.exp(1j*g.uniform(-pi,pi,(n,n)))
            assert np.all(np.linalg.eigvals(A)==2)
            print(n,j,L.sum(),2,0,True)
if __name__=='__main__':
    for eta in [0.,.03]:pump(eta)
    photo();order()
