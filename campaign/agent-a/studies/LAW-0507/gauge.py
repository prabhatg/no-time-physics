"""LAW-0507 entropy calculation. No Monte Carlo or input masses."""
from fractions import Fraction as F
from math import comb, factorial, asin, log, pi, exp, cos
from scipy.special import i0e

def unit_sum(d):
    # Inclusion-exclusion for sum of d independent uniform [0,1] variates.
    return sum((-1)**k*comb(d,k)*max(0,F(25,8)-k)**d for k in range(d+1))/factorial(d)
a = .64
s,t=unit_sum(6),unit_sum(7)
print('F6 F7',s,t)
c=log(2)*8/13+3*log(pi/a)-log(s)
b=log(pi/a)+2*log(s/t)
print('log likelihood upper slope %.12f intercept %.12f'%(c,b))
def divergence(x,p):
    return x*log(x/p)+(1-x)*log((1-x)/(1-p)) if x<1 else -log(p)
def bounds(label,D):
    r=3*D-c
    h=3*D+b
    print(label,'D %.10f rate %.10f intercept %.10f log_upper_4^4 %.10f'%(D,r,h,h-r*256))
    return r,h
p=2*asin(1/60)/pi
print('Haar smooth probability %.12f'%p)
r,h=bounds('all-smooth',divergence(1,p))
assert r>7.87 and h<17
r,h=bounds('smooth-60pct',divergence(.6,p))
assert r>.41 and h<10
r,h=bounds('angle-cut-.1-smooth-75pct',divergence(.75,.1/pi))
# Independent conservative rational inequalities for the 60% statement.
# exp(c)<320, exp(b)<22, and exp(5D)>29000.
assert F(22,7)>pi and pi>3.1415
assert (F(22,7)/F(16,25))**39*2**8 < (320*s)**13
assert (F(22,7)/F(16,25))*(s/t)**2 < 22
# p <= 11/1000 via asin(x) <= x/sqrt(1-x^2).
assert 4*10**6 < 121*3599*F(31415,10000)**2
D5=F(3,5)**3*F(2,5)**2/F(11,1000)**3
print('rational D5 lower',D5)
assert D5>25000
assert 320**5<25000**3
# Mean action tail via the exact Haar transform of exp(-k*(1-cos(theta))).
for k in (50,100,150):
    z=.004
    r,h=bounds('mean_action_.004_k%d'%k,-k*z-log(i0e(k)))
    if k==100: assert r>2
# Witness for a vector gauge twist at all-link integration:
# a nonconstant link weight averaged over cyclic shifts is unchanged.
from itertools import product
values = [0,1,2,3,4]
def weight(x):
    return (1+cos(2*pi*x[0]/5))**4*(1+cos(2*pi*(x[0]-x[1])/5))**2
w=sum(weight(x) for x in product(values,repeat=2))
for u in product(values,repeat=2):
    assert abs(w-sum(weight((x[0]+u[0],x[1]+u[1])) for x in product(values,repeat=2)))<1e-10
print('25 full-link cyclic changes of variables checked')
