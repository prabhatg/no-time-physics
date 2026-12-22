"""Two distinct readouts. Prospective design, no experimental fit."""
import numpy as np
from scipy.special import ndtr,ndtri
from scipy.stats import chi2,ncx2
from scipy.integrate import quad
from scipy.optimize import brentq
from z3 import Solver,Reals,unsat,sat
from z3 import simplify, is_true
from math import sqrt,exp,log,pi

# Log slopes with clock and inverse-ruler gain in the same units.
c,a,b,G=Reals('c a b G')
for title,prem,goal in [
    ('common rescale',[a==b],unsat),
    ('differential counterfeit',[a-b==G,G!=0],sat)]:
    S=Solver()
    S.add(*prem,(c+a)-(c+b)!=0)
    if goal==sat:S.add(c+a-G==c+b)
    assert S.check()==goal
    print(title,goal)
# Exact transfer through an interior plateau without any infinite-line approximation.
x,y,z=Reals('x y z')
C=1+z*z/2
def step(y):
    p,q=x,y
    for i in range(3):p,q=q,2*C*q-p
    return q
assert is_true(simplify(step(y)+step(2*C*x-y)==2*(8*C**4-8*C**2+1)*x,som=True))
print('interior four-step recurrence verified')
u=.05
L=32
j=np.arange(L)
sign=np.where(j<L//2,1,-1)
T=np.roll(np.eye(L),1,axis=0)
lap=2*np.eye(L)-T-T.T
def read(Om,s):
    # Unit speed and spacing in the synthetic coordinates. Sign-reversed spatial run.
    t=1.4/Om
    w=[]
    iz=[]
    for d in (-1,1):
        ww=Om*exp(s*d*u)
        H=lap+ww*ww*np.eye(L)
        e,V=np.linalg.eigh(H)
        p=(V@(np.cos(t*np.sqrt(e))*(V.T@np.ones(L)))).mean()
        omega=np.arccos(p)/t
        assert abs(omega-ww)<1.e-12
        w.append(omega)
        m=Om*np.exp(sign*s*d*u)
        M=lap+np.diag(m*m)
        f=.02*((j==0)|(j==16))
        F=np.linalg.solve(M,f)
        assert np.max(abs(F))<.05
        sample=[]
        for i in (8,24):
            R=(F[i+4]+F[i-4])/(2*F[i])
            k=np.arccosh(R)/4
            h=2*np.sinh(k/2)
            assert abs(h-m[i])<1.e-12
            sample.append(h)
        iz.append(sample)
    rt=np.log(w[1]/w[0])/(2*u)
    rx=.5*np.log(iz[1][0]*iz[0][1]/(iz[0][0]*iz[1][1]))/(2*u)
    return np.array([rt,rx])
for d in (0.,.05):
    pair=np.array([read(.3,1+d/2),read(.5,1-d/2)])
    assert np.allclose(pair[0]-pair[1],d,atol=1.e-12)
    print('injected, recovered time, inverse length','%.6f %.6f %.6f'%(d,*np.round(pair[0]-pair[1],10)+0.))

# Z(delta common) and Z(two free), each normalized relative to exact null.
def evidence(r,C,H=.2):
    A=np.linalg.inv(C)
    one=np.ones(2)
    chi=r@A@r
    sig=1/sqrt(one@A@one)
    mu=sig**2*one@A@r
    mass=ndtr((H-mu)/sig)-ndtr((-H-mu)/sig)
    common=.5*(mu/sig)**2+log(sqrt(2*pi)*sig*mass/(2*H))
    sx=sqrt(C[0,0])
    slope=C[0,1]/sx
    sy=sqrt(C[1,1]-slope*slope)
    def part(q):
        m=r[1]+slope*q
        return exp(-.5*q*q)/sqrt(2*pi)*(ndtr((H-m)/sy)-ndtr((-H-m)/sy))
    p,err=quad(part,(-H-r[0])/sx,(H-r[0])/sx,epsabs=1.e-12,epsrel=1.e-12)
    assert err<1.e-9
    free=.5*chi+log(2*pi*sqrt(np.linalg.det(C))*p/(2*H)**2)
    return common,free

def design(n=200,cal=.003,scale=1.):
    one=np.ones(2)
    C=np.diag((scale*np.array([.005,.02])/u)**2)*2/n+2*cal**2*np.ones((2,2))
    A=np.linalg.inv(C)
    s=1/sqrt(one@A@one)
    power=lambda d:ncx2.sf(chi2.ppf(.95,2),2,(d/s)**2)
    d90=brentq(lambda d:power(d)-.90,.01,1.)
    print('pairs ref noise x, SEt SEx SEcommon 95halfwidth P(.05) d90',n,cal,scale,
          *('%.7f'%i for i in [*np.sqrt(np.diag(C)),s,s*ndtri(.975),power(.05),d90]))
    if (n,cal,scale)==(200,.003,1.):
        print('covariance %.8f %.8f %.8f'%(C[0,0],C[0,1],C[1,1]))
        dif=np.array([1,-1])
        print('95halfwidth time minus inverse length %.7f'%(ndtri(.975)*sqrt(dif@C@dif)))
        for mean in (np.zeros(2),one*.05,np.array([.05,0.])):
            print('mean t,x ln Zcommon/Z0 ln Zsplit/Z0','%.3f %.3f %.6f %.6f'%(*mean,*evidence(mean,C)))
        print('log ratio 95 halfwidth at +u %.8f'%(s*ndtri(.975)*u))
design()
design(n=50)
design(cal=.01)
design(scale=2.)
print('nominal derivative d loggap / d signal')
for Om in (.30,.50):
    th=1.4
    k=2*np.arcsinh(Om/2)
    # y is the mean phase at time t relative to the initial mean. R is the symmetric spatial ratio.
    print('Omega %.2f time(dlogOmega/dy) %.6f R %.6f space(dlogz/dlogR) %.6f'%
          (Om,-1/(th*np.sin(th)),np.cosh(4*k),1/(8*np.tanh(k/2)*np.tanh(4*k))))

# Secondary diagnostic. A rejection of the null need not identify the response in space.
def contrast_power(n):
    sd=sqrt(2*(.005**2+.02**2)/(.05**2*n))
    return ncx2.sf(chi2.ppf(.95,1),1,(.05/sd)**2)
nmin=next(i for i in range(1,5001) if contrast_power(i)>=.9)
print('exploratory power differential=.05 between channels %.7f n90 %d'%(contrast_power(200),nmin))
