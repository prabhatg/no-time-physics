"""Return spectrum via a rotated Laplace contour, plus an independent real DC integral."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad,quad_vec
from scipy.optimize import brentq
pi=np.pi
C=6**1.5/(4*pi)
def heat(t):
    # exp(-t) I0(t/3)^3, evaluated for Re(t)>0
    if abs(t)>1.e5:
        return (3/(2*pi*t))**1.5*(1+3/(8*t)+81/(128*t*t))**3
    return (ive(0,t/3)*np.exp(-1j*t.imag/3))**3
def chi(z):
    return quad(lambda u:(2*heat(u**-2-1).real/u**3)*np.exp(-z*(u**-2-1)),0,1,epsabs=1e-12,epsrel=1e-12)[0]
def delta(om,angle=pi/4):
    rot=np.exp(1j*angle)
    def integrand(x):
        t=rot*np.exp(x)
        return -np.expm1(1j*om*t)*heat(t)*t
    # Beyond t=1e5/om the dynamic part vanishes. Continue the static tail.
    L=1.e7/om
    return quad_vec(integrand,-36,np.log(L),epsabs=1e-33,epsrel=2e-10)[0]+2*(3/(2*pi))**1.5/np.sqrt(rot*L)*(1+3/(8*rot*L))
if __name__=='__main__':
    dc=chi(0)
    print('chi0 front ratio coefficient',dc,np.sqrt(1+dc),C)
    assert abs(dc-1.516386059)<1e-8
    for om in [.04,.01,.0001,1.e-8,1e-14,2.89899e-41]:
        r=delta(om)
        a=r/(C*np.sqrt(-1j*om))
        print('Omega, real and loss, ratio magnitude',om,r.real,-r.imag,abs(a))
        assert r.imag<0<r.real and abs(delta(om,pi/6)/r-1)<1e-7
    assert abs(a-1)<1e-8
    # Real negative multiplier at the corner for trapezoidal memory
    F=lambda y:y+1/y-2+2*(1+dc-chi(2*(y-1)/(y+1)))
    print('corner multiplier',brentq(F,-8,-1.01))
    # Reversible oscillator integral at two interior Laplace arguments
    for l,z in [(.25,.4+.6j),(1.6,.1-.4j)]:
        val=quad_vec(lambda u:(2/pi)*z*z/((u*u+z*z)*(u*u+l*l)),0,np.inf)[0]
        assert abs(val-z/(l*(l+z)))<1e-11
    print('reversible check passed')
    # Actual corner mode trajectory. h=1, |B|=sqrt(2), positive discrete bath
    lam=1-np.mean(np.meshgrid(*([np.cos((np.arange(8)+.5)*pi/8)]*3)),axis=0).ravel()
    for step,N in [(1,12),(.5,600)]:
        B=np.sqrt(2)
        x=y=1.
        q=np.zeros_like(lam)
        p=B*x-lam*q
        for i in range(N):
            z=2*x-y-step**2*B*(B*x+np.mean(p/lam))
            r=(q*(1-lam*step/2)+step*B*(z+x)/2)/(1+lam*step/2)
            f=B*z-lam*r
            E=.5*((z-x)/step)**2+B*B*x*z/2+np.mean(f*p/(2*lam)-step*(f*f-p*p)/8)
            if i==0: initial=E; total=0
            else:total+=step*np.mean((f+p)**2+prev)/8
            assert abs(E+total-initial)<1e-6*max(1,abs(E))
            prev=(f+p)**2
            q,p,x,y=r,f,z,x
        print('step, count, final displacement, energy, total loss',step,N,x,E,total)
        assert (abs(x)>10)==(step==1)
