"""Free-streaming cycle plus two benchmark production channels, in natural units."""
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import kv,zeta
from scipy.optimize import brentq
from scipy.stats import norm
pi=np.pi
ratio=(10.75/106.75)**(1/3)
Tnu=2.7255*8.617333262e-5*(4/11)**(1/3)
T=ratio*Tnu
def density(m,T,s):
    f=lambda x:x*x*np.hypot(x,m/T)/(np.exp(x)+s)
    return quad(f,0,80,epsrel=1e-10)[0]*T**4*2/pi**2
def power(d):return norm.sf(1.96-d)+norm.cdf(-1.96-d)
print('n maxMassEV earlyDNeff energyEquivAt1100 omegaH2_today nonrelRest zExcess power')
for n,L in zip([3,4,8,16,64],[92.83733091,85.00756094,79.43875197,78.24843520,77.88995592]):
    ms=2*n*.1973269804/L*np.sin(pi*(np.arange(n)+.5)/n)
    mf=2*n*.1973269804/L*np.sin(pi*np.arange(n)/n)
    rho=lambda t:sum(density(m,t,-1) for m in ms)+sum(density(m,t,1) for m in mf)
    early=30/7*n*ratio**4
    assert abs(rho(1e3*ratio)/(7*pi*pi/120*1e12)-early)<1e-6
    rec=rho(T*1101)/(7*pi*pi/120*(Tnu*1101)**4)
    unit=(1.973269804e-5)**3*10536.7
    now=rho(T)/unit
    rest=4*zeta(3)/pi**2*T**3*(ms.sum()+.75*mf.sum())/unit
    d=(3.046+early-2.99)/.17
    print(n,*('%.8g'%i for i in [max(ms.max(),mf.max()),early,rec,now,rest,d,power(early/.17)]))
# Real parent in equilibrium, two sterile daughters. Gamma convention defined below.
mp=1.22089e19
g=106.75
mS=100
mass=7e-6
def freeze(y):
    width=y*y*mS/(16*pi)
    Y=45*mp*width/(2*pi**4*1.66*g**1.5*mS*mS)*(3*pi/2)
    return Y*mass*2.742e8,width*mp/(1.66*np.sqrt(g)*mS*mS),Y
print('y abundance Gamma/H at mS yield')
for y in [1e-9,1e-8,1e-7,1e-8*np.sqrt(.120/freeze(1e-8)[0])]:
    print(*('%.8g'%v for v in (y,*freeze(y))))
# neutralino-like two-state Majorana WIMP. Integrate log Y in log x.
def out(rate,m=100,g=90):
    sv=rate/(.38937937e-27*2.99792458e10)
    A=2*pi**2/45*np.sqrt(g)*mp*m*sv/1.66
    def eq(x):return 45*2/(4*pi**4*g)*x*x*kv(2,x)
    def rhs(t,v):
        x=np.exp(t);Y=np.exp(v[0])
        return [-A/x*(Y-eq(x)**2/Y)]
    sol=solve_ivp(rhs,(0,np.log(1e5)),[np.log(eq(1))],method='Radau',atol=1e-10,rtol=1e-9)
    assert sol.success
    return m*2.742e8/(np.exp(-sol.y[0,-1])+A/1e5)
print('s-wave cm3/s, abundance')
for s in [1,2.2,3,brentq(lambda r:out(r*1e-26)-.12,.1,10)]:
    print('%.8g %.8g'%(s*1e-26,out(s*1e-26)))
