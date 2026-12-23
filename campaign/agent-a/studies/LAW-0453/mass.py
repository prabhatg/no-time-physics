"""Kottler branch and conditional response tests. Constants in SI except quoted energies."""
from math import sqrt,pi,log,exp,hypot
import numpy as np
from scipy.constants import G,hbar,c,e
from scipy.special import ndtr
from scipy.integrate import quad,solve_ivp
def out(tag,*z):print(tag,*[f'{v:.10g}' for v in z])
R=6371000.
earth=3.986004418e14/c**2
L=1.1e-52
H=L/3
def probe(r):
    u=earth/r
    w=u/r**2
    f=1-2*u-H*r*r
    q=-3*w*w/(H*H+2*w*w)
    y=(u-H*r*r)/f
    gap=hbar*c/e*(H*H+2*w*w)**.25
    return u,w,f,q,y,gap
def earthTest():
    E=probe(R)[-1]
    me,sd=510998.95069,.00016
    out('G Lambda hbar/c^3 observed unit-law needed-action-multiplier',G*L*hbar/c**3,1/(16*pi),c**3/(16*pi*G*L*hbar))
    out('branch crossing metres', (earth/H)**(1/3))
    out('earth gap eV reduced-Compton-m mass multiplier',E,hbar*c/(e*E),me/E)
    # Log-uniform multiplier alternative. Limit to ±12 sd for quadrature.
    evidence=quad(lambda z:exp(-z*z/2)/(sqrt(2*pi)*(me+z*sd)*60*log(10)), -12,12)[0]
    out('electron conditional lnBF unit vs flexible and log-prior penalty',-.5*((me-E)/sd)**2-log(sqrt(2*pi)*sd*evidence),-log(sqrt(2*pi)*sd*evidence))
    for r in [R,2*R,4*R,7*R,R+642000,R+23222000]:
        u,w,f,q,y,A=probe(r)
        assert f>0 and w>H and q < -1 and y<1
        v=(q+y)/(1+q)
        beta=np.linspace(0,1,1001)
        assert ((1+q)*beta**2-q-y>0).all()
        out('r/R w s q y gap/ref v2 limit_exponent',r/R,w,(4*w-H)/L,q,y,A/E,v,-y/q)
    _,_,_,q,y,_=probe(R)
    out('surface clock gradient ordinary and gap per m',y/R,(y+q)/R)
def compare(tag,obs,s,ref):
    # Template multiplier on the entire observable, not on an anomaly
    z=(obs-ref)/s
    q=obs/ref
    err=s/abs(ref)
    ln0=.5*((obs/s)**2-z*z)
    prior=(ndtr((2-q)/err)-ndtr((-2-q)/err))/4
    lnfree=-z*z/2-log(sqrt(2*pi)*err*prior)
    out(tag+' observation sd ref residual lnLrel lnBF_zero lnBF_uniform information',obs,s,ref,z,-.5*z*z,ln0,lnfree,1/err**2)
def gyro():
    # Exploratory extension: hold local orbital speed fixed, near-Earth weak field.
    r=R+642000
    u,_,f,q,y,_=probe(r)
    # q in probe is for mass exponent one. y equals fixed v²/c² at GR.
    slope= -4*q/(3*y)
    mean=(6601.8/6606.1-1)/slope
    err=18.3/6606.1/slope
    out('conditional GPB slope alpha SD 95lo 95hi Fisher',slope,mean,err,mean-1.96*err,mean+1.96*err,1/err**2)
    # Test parallel transport separately at larger compactness to avoid cancellation.
    # State S^t,S^r,S^phi, r=1. Ω=1 at orbit.
    for u,q in [(.01,0),(.04,.002),(.06,-.01),(.1,.02)]:
        f=1-2*u
        A,B,C=f,1/f,1.
        Ap=2*(u+q*f);Cp=2*(1+q)
        dt=sqrt(Cp/Ap)
        v2=C/(A*dt*dt)
        K=sqrt((1+q)*(1-3*u))
        D=np.array([[0,-dt*Ap/(2*A),0],[-dt*Ap/(2*B),0,Cp/(2*B)],[0,-Cp/(2*C),0]])
        sol=solve_ivp(lambda x,y:D@y,[0,2*pi],[0,1,0],rtol=1e-12,atol=1e-14,method='DOP853')
        assert sol.success and abs(sol.y[1,-1]-np.cos(2*pi*K))<1e-10
        assert abs(K*K-(1+q)**2*(1-v2)/(1+2*v2-2*q*(1-v2)))<1e-12
        out('spin u q v2 K final_radial',u,q,v2,K,sol.y[1,-1])
if __name__=='__main__':
    earthTest()
    compare('GPBgeodetic',6601.8,18.3,6606.1)
    compare('GPBdrag',37.2,7.2,39.2)
    compare('pulsarSpin',4.77,hypot(.655,.0007),5.0734)
    compare('LARES',.994,hypot(.002,.05),1.)
    compare('pulsarLoss',.999963,.000063,1.)
    compare('Cassini_gamma',1.000021,.000023,1.)
    gyro()
