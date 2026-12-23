"""Leading rest emission, independent shell check, two emitters and mode-energy audit."""
import numpy as np
from scipy.special import ive,ndtr
from scipy.integrate import quad
from scipy.constants import G,c,hbar,m_e,m_p,Julian_year
from numpy.polynomial.legendre import leggauss
u=np.sqrt(3.)-1
def say(label,*values):print(label,*('%.10g'%x for x in values))
def shell(w,N,pts):
    z,v=leggauss(N)
    a=np.arange(2*N)*np.pi/N
    x,y=np.sqrt(1-z[:,None]**2)*np.array([np.cos(a),np.sin(a)])[:,None,:]
    p=w*np.stack([x,y,z[:,None]+0*x],axis=-1).reshape(-1,3)
    jac=1/np.sqrt((1-p*p/4).prod(axis=1))
    weights=jac*np.repeat(v,2*N)/(4*N)
    k=2*np.arcsin(p/2)
    return weights.sum(),weights@np.cos(k@np.asarray(pts).T)/weights.sum()
def moments(w):
    # Dirichlet(1/2,1/2,1/2) moments over squared direction cosines.
    s=0.
    for m in range(18):
        for i in range(m+1):
            for j in range(m-i+1):
                v=1.
                for n in [i,j,m-i-j]:
                    for t in range(n):
                        v*=(.5+t)**2/(1+t)
                s+=v*(w*w/4)**m/np.prod(np.arange(m)+1.5)
    return s
def lattice(r):
    return quad(lambda t:np.prod([ive(n,2*t) for n in r]),0,np.inf,epsabs=1e-11)[0]
def lab():
    f=1-u*u/12
    R=f*f
    m=(1-R)/2-.01
    se=.05/np.sqrt(32)
    say('filtered ratio, threshold, z, size, power',R,(1+R)/2,m/se,ndtr(-m/se),ndtr(m/se)-.002)
    say('information ratio, expected log BF at closest means',1/se**2,2*m*m/se**2)
    # One traveling mode with conserved total crystal momentum zero.
    # State with n emitted quanta has matter momentum -n k (wrapped).
    # Linear vertex including both rotating and counterrotating terms.
    for N in [8,14]:
        for a in [1.,f]:
            h=1.e-4
            k=2*np.arcsin(u/2)
            b=np.diag(np.sqrt(np.arange(1,N)),1)
            n=np.arange(N)
            H0=np.kron(np.diag(n*u+1-np.cos(n*k)),np.eye(2))+np.kron(np.eye(N),np.diag([1.,0.]))
            V=h*(np.kron((b+b.T)*2/u,np.diag([1.,0.]))+
                 a*np.kron(1j*(b.T-b),np.array([[0.,-1j],[1j,0.]])))
            H=H0+V
            E,U=np.linalg.eigh(H)
            pair=np.sort(E[np.argsort(abs(E-1))[:2]])
            split=(pair[1]-pair[0])/(2*h)
            z=U@(np.exp(-1j*E*np.pi/(2*h*a))*U[0].conj())
            vals=np.abs(z.reshape(N,2))**2
            kinetic=vals.sum(axis=1)@(1-np.cos(n*k))
            field=vals.sum(axis=1)@(u*n)
            link=(z.conj()@V@z).real
            residual=kinetic+field+link+vals[:,0].sum()-1.
            assert abs(residual)<1e-11 and abs(split-a)<2e-5 and vals[1,1]>.9999
            say('N %d coupling splitRatio Pdark1 wave recoil interaction'%(N,),a,split,vals[1,1],field,kinetic,link)
    # An echo and field-energy check in a finite, pinned (mean removed) control.
    p=np.arange(16)*np.pi/16
    w=np.sqrt(sum(a*a for a in np.meshgrid(*([2*np.sin(p)]*3)))).ravel()[1:]
    for t in (1.,5.,20.):
        chi=lambda t:np.sum((1-np.cos(w*t))/(2*w**3))/4096
        independent=np.sum(abs(1-np.exp(1j*w*t/2))**4/(4*w**3))/4096
        assert abs(4*chi(t/2)-chi(t)-independent)<1e-13
        ef=np.sum((1-np.cos(w*t))/w**2)/4096
        say('T chiRamsey chiHahn Efield per epsilon',t,chi(t),independent,ef)
if __name__=='__main__':
    pts=[(1,0,0),(2,0,0),(3,0,0),(4,0,0),(5,0,0),(3,4,0),(6,0,0),(7,0,0),(8,0,0),(4,4,4)]
    A,_=shell(u,48,pts)
    assert abs(A-moments(u))<1e-12
    coeff=.5*u**3*A/(1+u)
    assert (1-u*u/12)**(-1.5)<A<(1-u*u/4)**(-.5)
    say('wave recoil A coefficient',u,u*u/2,A,coeff)
    for m in [m_e,m_p]:
        say('separate one-mass benchmarks a(m) eps lifetime(yr)',hbar/(m*c),4*np.pi*G*m*m/(hbar*c),hbar**2/(coeff*G*m**3*c*Julian_year))
    a,C=shell(1.,48,pts)
    b,D=shell(1.,96,pts)
    assert abs(a-b)<1e-12 and np.max(abs(C-D))<1e-12 and abs(moments(1)-a)<1.e-9
    for pt,v in zip(pts,C):
        k=lattice(pt)
        say('offset %d %d %d Rstatic cross continuum'%pt,1/(4*np.pi*k),v,np.sinc(np.linalg.norm(pt)/np.pi))
    assert abs(6*(lattice([0,0,0])-lattice([1,0,0]))-1)<1e-9
    lab()
