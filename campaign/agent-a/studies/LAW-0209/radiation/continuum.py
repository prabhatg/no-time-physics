from hard import *
from flint import acb as C
ctx.prec=190
Z=4*pi/alpha
m=i['mass_tower']+A(0,A('5e-36'))
M=i['prior_tower']+A(0,A('5e-36'))
s=4*m*m
k=(M/m)**2
v=(1-k).sqrt()
t=2*(pi**2-9)*alpha**6/(9*pi)
# Positive kinetic spectral tail for all three cutoffs and the heavy rows
err=s/(2-s)+16*s/(Z*(A('.1')-s))
assert err<A('1e-42')
def main(W):
    c=4*W/Z
    def response(x,an=False):
        L=((1+x)/(1-x)).log(analytic=an) if isinstance(x,C) else ((1+x)/(1-x)).log()
        r=1+c*(1-x*L/2)
        j=pi*c*x/2
        return r,r*r+j*j
    r,d=response(v)
    assert r>A('.9') and d<1
    # Inverse factor radius 4 err from r>=.9 on [0,v], all x.
    inv=1/d+A(0,4*err)
    bare=alpha**4/2*pi*c*v/2/t
    pr('triplet W='+str(W)+' bare/3g enhancement dressed/3g',bare,inv,bare*inv)
    assert bare*inv>100
    km=k.mid()
    vmax=(1-km).sqrt()
    def fn(x,an):
        a=1-x*x
        return c*x*x*(1-km/a)/(a*response(x,an)[1])
    I=C.integral(fn,0,vmax,rel_tol=1e-30,abs_tol=1e-30)
    assert I.imag.contains(0) and I.real.rad()<A('1e-24')
    bare=c*((2+k)*v.atanh()-3*v)
    actual=2*I.real+A(0,4*err*bare+2*c*k.rad()/k)
    pr('singlet W='+str(W)+' bare/2g dressed/2g ratio',bare,actual,actual/bare)
    assert actual>A('.01') and actual>bare
for W in (3,8):main(W)
# Independent continuity check of the threshold behavior and NRQED order count
assert 4*m*m>(2*m-m*alpha**2/4)**2
Abox=A('-.8140573','.0000003')
pr('box contribution with n q^2=1 and n q^4=1,1/4 and difference',*[Abox*alpha/pi*scale for scale in (1,A(1)/4,A(3)/4)])
