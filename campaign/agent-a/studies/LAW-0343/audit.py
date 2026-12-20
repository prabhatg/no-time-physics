"""Single-shot bounds and a 4D positive spectral challenge, independent evaluator."""
from math import pi, sqrt, expm1, log1p, exp, sinh, cosh, sin, cos, acos
from scipy.integrate import quad
from scipy.special import j1

def integ(fun,a=1,b=2):
    return quad(fun,a,b,epsabs=2e-13,epsrel=2e-13,limit=300)[0]

def volume(e):
    return 4*pi*e*integ(lambda r:r*r/(sqrt(r*r+e)+r))
def form(w):
    a=acos(sqrt(w))
    return (8/pi)*(-a*cos(2*a)/2+sin(2*a)/4-a/4+sin(4*a)/16)

def line(*v):
    print(*['%.10g'%x for x in v])
print('width volume mean_count empty_probability optimized_RSD constant_RSD')
rho=1e4
for e in [1,1e-2,1e-4,1e-6,1e-8]:
    v=volume(e)
    n=rho*v
    p=-expm1(-n)
    sd=sqrt(exp(-n)/p)
    line(e,v,n,exp(-n),sd,1/sqrt(n))
    assert sd<=1/sqrt(n)
print('rho_at_RSD_0.001 optimized constant')
line(log1p(1e6)/volume(1e-6),1e6/volume(1e-6))
print('uniform dw tube rival and cone on 1, w/e')
line(1,1,.5,0)
mu=1.5
print('no tilt constant cone mean_count RSD')
line(mu*rho,1/sqrt(mu*rho))
print('exp attenuation rapidity mean_count mean RSD global_mean_count')
for h in [0,1,2]:
    def f(r,sgn):
        u=r*sinh(h)
        return r*exp(sgn*r*cosh(h))*(sinh(u)/u if u else 1)
    lam=rho*integ(lambda r:f(r,-1))
    var=integ(lambda r:f(r,1))/rho
    total=rho*integ(lambda z:0.5/(cosh(h)-z*sinh(h))**2,-1,1)
    assert abs(total/rho-1)<1e-10
    line(h,lam,mu,sqrt(var)/mu,total)

print('mass width direct delta+tail squared_disk_transform absolute_error')
for m in (0,1,10,100):
    for e in (1,1e-2,1e-4):
        k=m*sqrt(e)
        x=1-integ(lambda r:form(r*r)*k*j1(k*r),0,1)
        y=(4*j1(k/2)/k)**2 if k else 1.
        line(m,e,x,y,abs(x-y))
        assert abs(x-y)<1e-9
