"""Scores use fixed calibrations. Limits are sensitivity proxies where labelled."""
import numpy as np
from math import log,sqrt,hypot,pi,exp,cosh
from scipy.stats import norm
from scipy.integrate import quad
def report(label,mu,err,signal,unsigned=False):
    y=mu/err
    a=signal/err
    # marginalize transfer sign if not known
    def logR(x):
        v=x*a
        return -v*v/2+(np.logaddexp(v*y,-v*y)-log(2) if unsigned else v*y)
    if abs(a)>5:
        B=sqrt(2*pi)*exp(y*y/2)*(norm.cdf(2*abs(a)-y)-norm.cdf(-2*abs(a)-y))/(4*abs(a))
    else:
        B=quad(lambda s:exp(logR(s)),-2,2)[0]/4
    print(label,'signal,signal/SD,ln LR1,Bfree0,Fisher(signed)',signal,a,logR(1),B,a*a)
dn=2.4e-16
mer=7.4e-30/1.5e-10
xe=.364e-17*.037*13*.0155
print('Hg,Xe indicative transfer',mer,xe)
for label,theta in [('local',0),('Earth',6.96e-10),('Sun',9.87e-9),('galaxy',5.9e-7),('dynamicEarth',6.092135510884336e-14/6)]:
    for N in [1,6]:
        t=N*theta
        report(label+str(N)+'n',0,hypot(1.1,.2)*1e-26,t*dn)
        report(label+str(N)+'Hg',2.20e-30,hypot(2.75,1.48)*1e-30,t*mer,True)
        report(label+str(N)+'Xe_proxy',0,1.4e-27/1.96,t*xe)
for N in [1,6]:
    for S in [1.2e-16,dn,3.6e-16]:
        report('year_proxy'+str(N),0,6.8e-26/1.96,S*1.65e-10*N)
print('neutron critical transfer six, annual',6.8e-26/(1.65e-10*6))
rho=-3.37337
D=1+.2*rho
for k in [.5,-.002331660168950134]:
    for f in [1,(.658+.020-rho*(-.181-.006))/D]:
        report('Xe_spin',3.1,65.4,10.4123821732*k*f,True)
    report('Hg_spin_proxy',0,9.1e-21/1.96,2*2.15310763e-23*k)
    report('Rb_spin',5.8,hypot(1.7,6.6),15*2*2.15310763e-23*k/3.4e-18)
report('MICROSCOPE_common',-1.5,hypot(2.3,1.5),0)
report('MICROSCOPE_per_1e-15',-1.5,hypot(2.3,1.5),1)
# dimensionless time in years, centered windows distributed over three years
t=(np.arange(36)+.5)/12
c=np.sinc(1/12)*np.cos(2*pi*t)
X=np.column_stack([np.ones_like(t),t-t.mean(),np.sin(2*pi*t)])
P=np.eye(36)-X@np.linalg.pinv(X)
sigma=2.7
se=sigma/np.sqrt(c@P@c)
assert se<.65
bias=.25
bound=.65
T=bias+norm.isf(.005)*bound
size=norm.sf((T-bias)/bound)+norm.cdf((-T-bias)/bound)
print('annual SD, threshold, size, Fisher slope one,six',se,T,size,(3.96/bound)**2,(23.76/bound)**2)
for A in [3.96,23.76,7.623e-13]:
    p=norm.sf((T-A+bias)/bound)
    print('annual signal, lower power before and after invalid budget',A,p,max(0,p-.002))
print('null p at zero beta fixed exactly',2*norm.sf(T/bound))
# matched-radius laboratory controls
cut=(1.259921049894873+1.2270693001979842)/2
error=norm.sf((1.259921049894873-cut-.003)/(.02/4))
print('rotor cut,size,power net',cut,error,1-error-.002)
assert size<.01 and error<.008
