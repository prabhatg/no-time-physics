"""SI and eV/fm. Numerical constants and experimental inputs documented in atom.md."""
from math import sqrt,pi,hypot,exp,sin,erfc
from statistics import NormalDist
from scipy.integrate import quad
from scipy.optimize import minimize
import numpy as np
h=6.62607015e-34/1.602176634e-19
c=299792458
hc=h*c*1e15
alpha=1/137.035999206
me=510998.95
mu=me/(1+me/938272088.)
re=alpha*hc/(2*pi*me)
a=hc/(2*pi*mu*alpha)
hart=mu*alpha**2
B=2*hart/(3*h*a*a)
print('r_e fm %.9f a fm %.9f Hartree eV %.9f 1S Hz/fm2 %.4f'%(re,a,hart,B))
print('NIST deviation Hartree %.9g'%(13.598433/hart-.5))
r2=27/125*re**2
print('b fm %.8f min r fm %.8f min r2 %.8f DEC radius %.8f membrane %.8f'%(3*re/5,sqrt(r2),r2,4*sqrt(r2)/3,.75*re))
# Direct Coulomb integral in radial coordinates. E/(alpha hbar c).
for k in (1.,2.,3.,5.,10.,20.):
    b=re*(.5+.5/(2*k-1))
    E=(1+quad(lambda x:x**(2*k-2),0,1)[0])/(2*b)
    print('enclosed power',k,'rms %.9f U/M %.9f'%(b*sqrt(k/(k+2)),re*E))
    assert b*b*k/(k+2)>=r2-1e-12
# Convex discrete independent minimization of cost at fixed moment 3/5.
for n in (20,60,100):
    x=np.arange(1,n+1)*1.3/n
    C=1/np.maximum.outer(x,x)
    opt=minimize(lambda p:p@C@p/2,np.ones(n)/n,jac=lambda p:C@p,
        bounds=[(0.,1.)]*n,constraints=[dict(type='eq',fun=lambda p:p.sum()-1),
        dict(type='eq',fun=lambda p:p@x**2-.6)],method='SLSQP',options={'ftol':1e-12,'maxiter':400})
    assert opt.success and .6<=opt.fun<.601
    print('radial stencil',n,'min %.8f'%opt.fun)
crit=NormalDist().inv_cdf(1-.025/24)
z90=crit+NormalDist().inv_cdf(.90)
R=.84087
dR=.00039
mass_ratio=me/105658375.5
for label,r,s in [('MPQ',.8406,.0015),('Lamb',.833,.010),('high-n',.8433,.0031),('high-n-alt',.8422,.0031)]:
    # The shell result uses a conservative apparent nuclear coefficient of zero.
    pred=sqrt(r2)
    diff=r*r-R*R
    err=2*hypot(r*s,R*dR)
    worst=2*(r*s+R*dR)
    z=(r-pred)/s
    z0=(r-R)/hypot(s,dR)
    print(label,'r2 %.8f optical upper r %.8f excess %.9f se %.9f worst %.9f'%(r*r,r+crit*s,diff,err,worst))
    print('standard z %.5f loss %.6f flux z %.4f loss %.2f powerSE %.6f'%(z0,.5*z0*z0,z,.5*z*z,abs(r-pred)/z90))
    print('required negative energy in M %.7f conservative mass cancellation %.7f'%(
        sqrt(r2)/r-1,sqrt(r2)/(r+crit*s)-1))
    print('difference limit fm2 %.9f common-scale predicted %.9f'%(diff+crit*worst,r2*(1-mass_ratio**2)))
# Optical combinations, shifts in Hz from electron size alone
for label,k in [('1S2S',-7/8),('2S6P',-1/8),('2S2P',1/8),('C6P',29/216),
                ('C10S',1/1000-1/8+7/8*(1/4-1/100)/(3/4))]:
    print('clock',label,'Hz/fm2 %.5f minimum magnitude Hz %.3f'%(B*k,abs(B*k*r2)))
print('raw optical ratio %.13g'%(730690248610790/2466061413187035))
print('C6P Hz %.3f'%((27*730690248610790-8*2466061413187035)/27))
# Check shells against exact elementary radial kernels
for t in (1e-5,1e-4,.01,.4,1.,3.,12.):
    def weight(x):
        return x*(1-x/t)*exp(-x)
    s=quad(lambda x:weight(x)*(2-x)**2/8,0,t,epsabs=1e-20)[0]
    p=quad(lambda x:weight(x)*x*x/24,0,t,epsabs=1e-20)[0]
    assert abs(s-p-t*t*exp(-t)/12)<1e-13
    print('shell R/a',t,'normalized %.9f'%((s-p)*12/t**2))
t=.4
k1=1-1/t+(1+1/t)*exp(-2*t)
assert abs(k1-quad(lambda x:4*x*(1-x/t)*exp(-2*x),0,t)[0])<1e-13
for d in (.02,.009):
    lower=d*k1-d*d*(4*t/3)/(.375-d*k1)
    print('outside',d,'K1 %.8f energy floor Hartree %.9f effective r2 floor %.9f'%(k1,lower,exp(-t)*(1-d)**5*r2))
A=25*re/36
print('signed shells fm %.8f %.8f'% (A,2*A))
for x in (1.,2.,3.):
    F=(4*sin(x)/x-sin(2*x)/(2*x))/3
    print('transfer MeV %.6f signed F %.9f rate %.9f'%(x*hc/(2*pi*A*1e6),F,F*F))
print('signed smeared electron Lamb r2 %.9g'%(4*A*A/3*(exp(-A/a)-exp(-2*A/a))))
print('critical',round(crit,7),'design z',round(z90,7))
