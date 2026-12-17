"""Independent numerical quadratures of the dispersion integrals."""
from math import pi,sqrt
from scipy.integrate import quad

G=10.
L=100.
d=.0001
x=4.16278912046e-16
r=.1496283575
D=G*L**2/(L+d)
def mass(t):
    s=t*t+d*d
    X=1-s+D-G*L**3/(L*L+t*t)-r*r*x*x/(x*x-s)
    Y=G*L**2*t/(L*L+t*t)
    return 2*t*Y/(X*X+Y*Y)/pi
def integrate(fun):
    bins=[0,1e-5,.001,.01,.1,1.,10.,100.,1000.,float('inf')]
    return sum(quad(fun,a,b,epsabs=1e-12,epsrel=2e-12)[0] for a,b in zip(bins,bins[1:]))
for n in [-1,0,1]:
    a=integrate(lambda t:mass(t)*(t*t+d*d)**n)
    # s^-1 also receives a light pole of tiny weight but unusually small denominator
    light=r*r*x*x*((1-r*r)*x*x)**n
    v={-1:1/(1-r*r),0:1,1:1+D}[n]
    print('moment, continuum, pole leading, target',n,*['%.9g'%z for z in [a,light,v]])
    assert abs(a+light-v)<1e-8
for z in [1e-8,.001,.1,1,100,10000]:
    a=integrate(lambda t:mass(t)/(t*t+d*d+z))
    b=1/(1+z+D-G*L**2/(L+sqrt(z+d*d))-r*r*x*x/(x*x+z))
    print('z continuum full',z,'%.9g %.9g'%(a,b))
    assert abs(a-b)<1e-9
