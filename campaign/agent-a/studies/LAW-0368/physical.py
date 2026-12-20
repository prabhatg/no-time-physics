"""Linear scalar gravity. Two independent radial stress tests."""
from math import comb, factorial, fsum, pi, sin
from fractions import Fraction as Q

def j(x):
    return sin(x) / x if x else 1.0

def integral(f,n):
    return (f(0)+f(1)+fsum((4 if i%2 else 2)*f(i/n)
                            for i in range(1,n))) / (3*n)

def check(a,b):
    assert abs(a-b)<1e-9,(a,b)

# Isotropic photon gas + thin shell. Tension per length is pR/2.
area=4*pi
vol=area/3
p=1/(3*vol)
wall=-2*area*p/2
bad=1+3*p*vol+2
check(bad+wall,3)
check(bad,4)
print('cavity dust closed no_wall_pressure %.6f %.6f %.6f' % (3,bad+wall,bad))

# Polynomial source. Taylor expansion against analytic radial moments.
def series(w):
    q=Q(w)
    def moment(k):
        return sum((-1)**m*Q(comb(4,m),3+2*m+2*k) for m in range(5))
    return float(-4*q*q*sum((-q*q)**k*moment(k)/factorial(2*k+1)
                             for k in range(18)))
print('poly omega N512 N1024 moments')
for w in [0,.25,.5,1.,2.]:
    def radial(r):
        s=1-r*r
        return r*r*j(w*r)*(24*s*s*(3*r*r-1)-3*w*w*s**4)
    a,b = [integral(radial,n) for n in (512,1024)]
    ref=series(w)
    check(a,b)
    check(b,ref)
    assert ref<0 if w else ref==0
    print('%.3f %.11f %.11f %.11f' % (w,a,b,ref))

# Self-bound fluid. Include displacement of the surface at r=1.
c=.5
w=c*pi
eps=.001
surface=-1/pi**2
print('sound N total_mass volume edge total reduced')
for n in (512,1024):
    def f(r):
        return r*r*j(pi*r)
    mass=integral(f,n)+surface
    check(mass,0)
    volume=(1+3*c*c)*integral(lambda r:f(r)*j(w*r),n)
    edge=surface*j(w)
    total=volume+edge
    exact=4*c*c*j(w)/(pi*pi-w*w)
    check(total,exact)
    assert .01<total<1
    print('%d %.11f %.11f %.11f %.11f %.11f' %
          (n,mass,volume,edge,total,exact))
power=.5*(w*4*pi*eps*exact)**2
energy=c*c*eps**2/pi
print('power/G mode_energy energy_loss_rate/G %.11g %.11g %.11g' %
      (power,energy,power/energy))
