"""Stdlib-only numerical checks of the exact arguments in math-audit.md."""
from cmath import exp as phase
from math import asin, cos, pi, sin, sqrt

def p(x):
    return 3*x**3+x**2-1j*x-3j

def bisect(fn, lo, hi):
    assert fn(lo)*fn(hi)<0
    for _ in range(64):
        mid=(lo+hi)/2
        if fn(mid)*fn(lo)>0:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2

def moments(xs,ps,k):
    return sum(t*x**k for t,x in zip(ps,xs))

for j in range(513):
    u=phase(2j*pi*j/513)
    f=[u**k-1 for k in (1,2,3)]
    val=32+12*f[0].real-2*f[0].imag-12*f[1].imag-18*f[2].imag
    assert abs(val-abs(p(u))**2)<1e-11
print('unit-circle nonnegative polynomial checks 513')
# p(exp(it)) divided by a fixed phase times exp(3it/2) is real.
def realroot(t):
    return (p(phase(1j*t))*phase(-1.5j*t+1j*pi/4)).real
roots=[phase(1j*bisect(realroot,l,h)) for l,h in [(0,1),(2,3),(4,5)]]
assert max(abs(p(x)) for x in roots)<1e-12
# Invert first moments by exact quadratic Lagrange polynomials.
a,b=(3+2j)/5,(1+4j)/5
ps=[]
for j,x in enumerate(roots):
    y,z=roots[j-1],roots[j-2]
    t=(b-(y+z)*a+y*z)/((x-y)*(x-z))
    assert abs(t.imag)<1e-12 and t.real>0
    ps.append(t.real)
assert abs(sum(ps)-1)<1e-12
for k,target in enumerate([-1+1j,-2+2j,-3+7j/3],1):
    assert abs(2.5*(moments(roots,ps,k)-1)-target)<1e-12
print('optimal positive probabilities',*[f'{t:.9f}' for t in ps])
print('g3/r = -3 + 7i/3, sharp miss = 2/3')
# Direct Schur complements of moment Gram matrices throughout the cap interval.
for j in range(101):
    cap=2+j/100
    a=1+(-1+1j)/cap
    b=2*a-1
    center=(2*a*b-a**3-a.conjugate()*b*b)/(1-abs(a)**2)
    radius=1-(abs(a)**2+abs(b)**2-2*(a*a*b.conjugate()).real)/(1-abs(a)**2)
    assert abs(cap*(center-1)-(-3+3j-2j/(cap-1)))<1e-12
    assert abs(cap*radius-2*(cap-2)/(cap-1))<1e-12
print('direct second-order Schur complements 101')
end=bisect(lambda t:sin(t)-.9*t,.1,1.)
print('force phase cap %.10f'%end)
for j in range(1,101):
    mu=end*j/100
    a=asin(.9*mu)
    t=(mu-a)/(2*pi)
    assert -1e-15<=t<=1
    z=((1-t)*phase(1j*a)+t*phase(1j*(a+2*pi)))
    assert abs(z.imag-.9*mu)<1e-13 and abs(z.real-sqrt(1-(.9*mu)**2))<1e-13
    assert abs((1-t)*a+t*(a+2*pi)-mu)<1e-13
    assert all(sin(i/10)<=sin(mu)+(i/10-mu)*cos(mu)+1e-13 for i in range(200))
print('wrapped impulse witnesses 100, supporting tangent checks 20000')
