"""A compact perturbation of the dual potential, with no catalog inputs."""
import math
from statistics import NormalDist
from z3 import Real, Solver, Or, unsat
t,z,r,x,e,h,k = map(Real,'tzrxehk')
def reject(label, *args):
    s = Solver()
    s.add(*args)
    verdict = s.check()
    print(label,verdict)
    assert verdict==unsat

# B(t) = t^3 (1-t)^3, t=(y-1)/3. Derivatives of 3 B wrt y.
y=1+3*t
B=t**3*(1-t)**3
p=3*t**2*(1-t)**2*(1-2*t)
q=2*t*(1-t)*(1-5*t+5*t*t)
# Coefficients of powers of a formal increment of t, scaled below by dt/dy.
a=[0,0,0,1,-3,3,-1]
def diffpoly(i):
    return sum(a[j]*math.comb(j,i)*t**(j-i) for j in range(i,7))
reject('derivatives',Or(B!=diffpoly(0),p!=diffpoly(1),3*q!=2*diffpoly(2)))
reject('contact with base',Or(t==0,t==1),Or(B!=0,p!=0,q!=0))
reject('acceleration increment at y=2',y==2,81*p!=4)
reject('slope envelope',t>=0,t<=1,Or(7*q*y-7*p>=y,7*q*y-7*p<=-y,2*q>=1,2*q<=-1))
# z=exp(x), r=exp(2). Standard exp inequalities supplied.
from fractions import Fraction as Q
# In the exp(2) series, term k+1 over term k is at most 1/3 after k=5.
assert sum(Q(2**j,math.factorial(j)) for j in range(5))+Q(32,120)*Q(3,2)<8
reject('base F prime above 1/2',x>0,z>=1+x,2*z*(z-1)-x*z<=(z-1)**2)
reject('minus y nu prime decreases with x, band only',x>=1,z>1,z-1-x*(z+1)>=0)
reject('endpoint slope margin',r>1,r<8,7*r<=(r-1)**2)
reject('log slope for modified response',2*h>1,7*k>1,t>=0,t<=1,
       2*q>-1,7*q*y-7*p<y,Or(h+q<=0,k*y<=q*y-p))
# Midpoint behavior in an isolated sphere with fixed baryon and radius standards.
f=2/(-math.expm1(-math.sqrt(2)))
dv=math.log1p(4/(81*f))/2
print('y=2 base, rival (acceleration units), log speed gap',*(f'{v:.9f}' for v in [f,f+4/81,dv]))
# Point alternatives, standard Gaussian log speed errors and a two-sided 5% test.
N=NormalDist()
def power(s):
    d=dv/s
    u=N.inv_cdf(.975)
    return N.cdf(-u-d)+N.cdf(d-u)
print('SE, size-.05 power, base/rival at rival mean')
for se in (.01,.005,.0025):
    print(*(f'{v:.7f}' for v in (se,power(se),math.exp(-.5*(dv/se)**2))))
