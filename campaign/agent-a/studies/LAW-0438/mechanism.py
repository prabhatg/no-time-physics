"""SI. Independent time-domain and frequency-domain checks."""
from math import pi, log, exp, sqrt, expm1
from scipy.integrate import quad, solve_ivp
import numpy as np
G,c,h,kB,T,V=6.67430e-11,299792458.,6.62607015e-34/(2*pi),1.380649e-23,2.7255,369820.
r=3*log(3)/pi
f=(r+1/r)/2
tau=f*h/(2*kB*T)
L=tau*V
K=5e11
def H(x,y): # y=ck tau, x=omega tau
    D=1-1j*x-x*x/2
    return 1/(2-1/D-2*(x/y)**2)
def verify():
    print('trit coefficient, lag s, length m, corner Hz',f,tau,L,1/(2*pi*tau))
    # Normalized longitudinal source, time in tau. Source work ∫j p' dt.
    for y in (.5,2.,6.):
        def deriv(t,Y):
            p,v,q,w,heat,work=Y
            j=np.sin(pi*t/4)**2 if t<4 else 0.
            return [v,(j-2*p+q)*y*y/2,w,2*(p-q-w),w*w,j*v]
        sol=solve_ivp(deriv,[0,48],np.zeros(6),rtol=2e-11,atol=1e-13,method='DOP853',max_step=.05)
        p,v,q,w,heat,work=sol.y
        residual=np.max(abs(v*v/y**2+(p*p+(p-q)**2)/2+w*w/4+heat-work))
        rule=quad(lambda x: 2/pi*H(x,y).imag/x,0,np.inf,epsabs=2e-11,epsrel=2e-11)[0]
        print('ck_tau, work, outgoing, max energy error, dispersion integral',y,work[-1],heat[-1],residual,rule)
        assert sol.success and residual<1e-9 and heat[-1]>0 and abs(rule-1)<1e-8
    A=pi/2+(pi/4+1/f)/(1-2*(V/c)**2)**2
    white=h*G*f*K**3/(3*pi)*1e12
    ratio=3*A/(4*K*L)
    print('angular constant, white pW/kg, fraction bound, in-band pW/kg',A,white,ratio,ratio*white)
    ge=(1e6*1.602176634e-19-h*K*V)/(kB*T)
    print('Ge minimum exponent, largest wind energy eV',ge,h*K*V/1.602176634e-19)
    assert ge>4e9 and ratio*white<.001
    # Equal Gaussian mass densities displaced by d, stationary in medium.
    from math import erf
    m,s,d=1e-14,1e-6,2e-6
    EG=G*m*m*(1/(sqrt(pi)*s)-erf(d/(2*s))/d)
    print('stationary Gaussian EG J, dephasing /s, success bound',EG,f*EG/h,(1+sqrt(-expm1(-2*EG/(kB*T))))/2)
    for x in (.001,.1,1,10):
        print('omega*tau, loss/(omega*tau), record to twice dephasing', x,(1+x*x)**-2,np.tanh(x/f)**2)
if __name__=='__main__': verify()
