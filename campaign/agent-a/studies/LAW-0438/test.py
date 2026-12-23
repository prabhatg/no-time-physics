"""Real-space finite spheres and signed differential test. SI."""
from mechanism import *
from scipy.special import exp1
from scipy.stats import norm
from scipy.integrate import quad
M,r1,r2=.00484,1850.,4500.
R=(3*M/(4*pi*r1))**(1/3)
a=R*(1-r1/r2)**(1/3)
A=4*pi*G*L/3
def near(a,b,l):
    return 1-27/16*l*(a*a+b*b)/(b**3-a**3)+15/8*(1+int(a>0))*l**3/(b**3-a**3)
# Independent exact overlap quadrature, integrating gamma-delay tail to 60.
def overlap(x,y,s):
    if s>=x+y: return 0.
    if s<=abs(x-y): return 4*pi/3*min(x,y)**3
    return pi/(12*s)*(x+y-s)**2*(s*s+2*s*(x+y)-3*(x-y)**2)
def real(a,b,l):
    vol=4*pi/3*(b**3-a**3)
    def moment(t):
        def integrand(z):
            s=l*t*z
            return z*z*(overlap(b,b,s)+overlap(a,a,s)-2*overlap(a,b,s))/vol
        return 1.5*t*t*exp(-t)*quad(integrand,0,1,epsabs=1e-12)[0]
    return quad(moment,0,60,epsabs=2e-12,epsrel=2e-12)[0]
def rival(z):
    return (quad(lambda y:y*y*(1-9*y/16+y**3/32)*exp(-y/z),0,2)[0]+exp1(2/z))/(2*z**3)
def signal(speed):
    l=tau*speed
    return 4*pi*G*l/3*(r2*near(a,R,l)-r1*near(0,R,l))
if __name__=='__main__':
    for i,rho in [(0,r1),(a,r2)]:
        n=near(i,R,L)
        check=real(i,R,L)
        print('radii, density, factor, independent, drag m/s²',i,R,rho,n,check,A*rho*n)
        assert abs(n-check)<1e-11
    delta=signal(V)
    print('signed difference, limit ratio, required response fraction',delta,delta/8.8e-15,8.8e-15/delta)
    print('design gate >4e-13',delta>4e-13,'wind extremes',signal(V-30000),signal(V+30000))
    N=25
    sd=2e-13
    bias=5e-14
    cut=2e-13
    for corr in [0,.01,.05]:
        se=sd*sqrt((1+(N-1)*corr)/N)
        print('corr, SE, size, power at gate, power at prediction',corr,se,norm.sf((cut-bias)/se),norm.sf((cut-4e-13+bias)/se),norm.sf((cut-delta+bias)/se))
    se=sd/sqrt(N)
    print('99 percent point acceptance range',delta-bias-norm.ppf(.995)*se,delta+bias+norm.ppf(.995)*se)
    print('ideal Fisher for log lag, Asimov log BF H:0 with uniform bias')
    derivative=(signal(V*1.00001)-signal(V*.99999))/.00002
    def marginal(d):
        d=abs(d)
        return (norm.sf((d-bias)/se)-norm.sf((d+bias)/se))/(2*bias)
    print((derivative/se)**2, log(marginal(0)/marginal(delta)))
    gamma=4*pi*G*5514*tau/3
    annual=-2*gamma*31557600
    print('Earth damping per second, fractional/yr, m/yr, AU-scale tide/s',gamma,annual,annual*149597870700.,2*1.3271244e20/149597870700.**3*tau)
    print('bulk mechanical power W/kg dense',A*r2*V)
    for z in (10,5):
        print('rival z, solid ratio',z,rival(z))
    print('rival time, weight, frequency',.1/V,tau*V/.2,V/(.2*pi))
