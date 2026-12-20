"""Standing-wave responses in stationary finite-radius clusters."""
import numpy as np
from numpy import pi,sin,cos,sqrt
from numpy.polynomial.legendre import leggauss
def quad(order):
    z,w=leggauss(order)
    return (z+1)/2,w/2
def f(t):
    h=sin(pi*t)**4
    hp=pi*sin(2*pi*t)-pi/2*sin(4*pi*t)
    hpp=2*pi*pi*(cos(2*pi*t)-cos(4*pi*t))
    n=hpp+pi*pi*h
    return np.array([h,n,h+.1*n,hp])
def tab(z,w):
    norm=sqrt(f(z)**2@w)
    def row(t):
        return f(t)/norm[:,None]
    hat=row(z)@(w*np.exp(1j*pi*z))
    vac=abs(hat[:3])**2/(2*pi)
    comm=(hat[0]*hat[3].conjugate()).imag/pi
    integral=np.zeros(3)
    off=np.zeros(3)
    check=0.
    for u,du in zip(z,w):
        t=z*(1-u)
        r=row(t+u)
        s=row(t)
        C=(r*s)@w*(1-u)
        integral+=2/pi**2*du*(sin(pi*u)/pi-u*cos(pi*u))*C[:3]
        off+=4*du*u*(z*u*np.sinc(z*u)*(1-z)*u*np.sinc((1-z)*u)@w)*C[:3]
        check+=du*2*u*np.sinc(u)*.5*(1-u)*((r[0]*s[3]-r[3]*s[0])@w)
    assert max(abs(integral-off))<1.e-9
    assert abs(check-comm)<1.e-9 and abs(vac[1])<1.e-20
    return vac,integral,comm,check
def fmt(*vs):
    return ' '.join(f'{v:.11g}' for v in vs)
v,I,comm,check=tab(*quad(64))
v0,J,c,d=tab(*quad(32))
assert np.allclose(np.r_[v,I,comm,check],np.r_[v0,J,c,d],rtol=0,atol=1.e-10)
print("commutator free cluster",fmt(comm,check))
print("D test(product bound, projected vacuum, positive part, gap, ratio to diagonal term)")
for D in (2,4,8):
    a=3*D**2/4
    lam=a*sqrt(2)
    V=(lam/3)*(1-.5*I/D**4)
    bound=lam/3*(1-1/D**2)**2
    for name,val,rad in zip(("h","null","mixed"),v,V):
        assert rad>=bound and rad-val>1.e-3
        print(D,name,fmt(bound,val if val>1e-20 else 0,rad,rad-val,rad/(lam/3)))
    for b in [0,-3*D**4/4,2*a]:
        G=np.array([[0.,0.,0.],[a,0.,0.],[b,a,0.]])
        B=1j*(G-G.T)
        L=sqrt(2*a*a+b*b)
        U=np.array([a,-b,a])/L
        W=(B+L*(np.eye(3)-np.outer(U,U)))/2
        assert np.allclose(np.linalg.eigvalsh(W/L),[0,0,1],atol=1.e-12)
        assert np.allclose(W-W.T,B,atol=1.e-12)
for z in [0,.25,.5]:
    n=z/(1-z)
    S=-np.log(1-z)-n*np.log(z) if z else 0.
    print("exp(-beta*omega) var_multiplier U/omega entropy",fmt(z,1+2*n,.5+n,S))
for sign in [-1,1]:
    g=5/3; k=sign*4/3
    V=np.array([[g,0,k,0],[0,g,0,-k],[k,0,g,0],[0,-k,0,g]])/2
    W=V+.5j*np.kron(np.eye(2),np.array([[0,1],[-1,0]]))
    assert np.linalg.eigvalsh(W)[0]>-1.e-12
    print("same marginal two-mode control: sign local Qplus Pplus",sign,fmt(g/2,(g+k)/2,(g-k)/2))
