"""One canonically normalized hidden mode, in GeV, conditional completions only."""
from math import exp, expm1, sqrt, pi, log1p
from scipy.integrate import quad
def integrate(f):
    l=quad(f,0,1,epsabs=1e-65,epsrel=1e-10)[0]+quad(f,1,160,epsabs=1e-65,epsrel=1e-10)[0]
    a=quad(f,0,200,epsabs=1e-65,epsrel=1e-10)[0]
    assert abs(l/a-1)<1e-8
    return l
def fmt(*xs):return ' '.join('%.9g'%x for x in xs)
hc=1.973269804e-16; Mbar=2.435e18
for E in (13600,100000):
    print('pair threshold (m)',fmt(E,2*sqrt(6)*hc/E))
def cap(m,E):
    return E**2*max(0,1-4*(m/E)**2)**2.5/(1920*pi*Mbar**4)*3.89379e11
for M in (0,1,3):
    Z=6/(3+M)
    print('M Z X 1pct_mix rate/m at 2m',fmt(M,Z,0,.0001*Z,Z*sqrt(3)/(2*pi)))
for R in (.1,1.):
    def occ(x):return exp(-sqrt(x*x+1)/R)
    free=R*integrate(lambda x:x*x*log1p(-occ(x)))/(2*pi*pi)
    rho=integrate(lambda x:x*x*sqrt(x*x+1)*occ(x)/(1-occ(x)))/(2*pi*pi)
    print('T/m thermal f rho entropy',fmt(R,free,rho,(rho-free)/R))
    assert free<0 and rho>0
g=106.75;T=1000;rad=pi*pi*g*T**4/30;entropy=4*rad/(3*T)
for D in (.1,1.,10.):
    def n(x):
        a=sqrt(x*x+1);b=sqrt(x*x+4);h=pi*D
        return exp(-2*h*a)*expm1(-3*h/(a+b))**2/(expm1(-2*h*a)*expm1(-2*h*b))
    N=integrate(lambda x:x*x*n(x))/(16*pi*pi)
    rho=integrate(lambda x:x*x*n(x)*sqrt(x*x+4)/2)/(16*pi*pi)
    pr=integrate(lambda x:x**4*n(x)/(6*sqrt(x*x+4)))/(16*pi*pi)
    assert 0<pr/rho<1/3
    print('m*tau n rho pressure w',fmt(D,N,rho,pr,pr/rho))
    for k in [1e-25,1e-22,1e-19,5e-19]:
        m=sqrt(6)*hc/k
        ratio=N*m**4/entropy/8.17e-11
        print('k m eta pp13 pp100 yield dark/baryon rho/rad in_window',fmt(k,m,6*(1.616255e-35/3/k)**2,cap(m,13600),cap(m,100000),N*m**3/entropy,ratio,rho*m**4/rad),2.7<=ratio<=10.8)
        assert cap(m,100000)<1e-40
