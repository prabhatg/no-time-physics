"""Numerical constant-mode comparison. No final-value assumption."""
from math import *
from scipy.integrate import quad
import sympy as sp
D=sqrt(6)/4;c=sqrt(6)/(2*pi);U=.3440434108371
def series(w):
    if w<.01:return fsum((-1)**i*(i-1)*w**i/i for i in range(2,15))
    return log1p(w)-w/(1+w)
def constant(h,r,j,end):
    d=sqrt(1.5/pi)*h*h/r**2
    def f(x):
        w=d*x
        a=1+2*w-2*w*(1+w)*log1p(1/w)
        v=2*series(w)/d**2
        return a*exp(-v)*(3-4*v if j else 1)
    return 2*r*r*d/(sqrt(6)*h**4)*quad(f,0,end,epsabs=2e-12,epsrel=2e-12,limit=300)[0]
for r in [1,1.375,1.5,4,16]:
    for h in [.02,.1,.25,1]:
        for j in [0,1]:
            k=constant(h,r,j,4096)
            k2=constant(h,r,j,2048)
            assert abs(k-k2)<1e-8
            ratio=1/(2*h*h*(D+k+c*log1p(U*k)))
            print(r,h,j,'k and ratio %.9g %.9g'%(k,ratio),'flag' if abs(1-ratio)>.1 else 'in band')
for r in [1,1.5,4]:
    for h in [.01,.001,.0001]:
        d=sqrt(1.5/pi)*h*h/r**2
        k=constant(h,r,0,64)
        residual=k-1/(2*h*h)-c/r**2*(log(d)+5/3-.5772156649015329/2)
        print('asymptotic residual',r,h,'%.5g'%residual)
        if h==.0001: assert abs(residual)<2e-6
# Ordered pair moments. The third coordinate is radial.
u,s=sp.symbols('u s')
def moment(j):
    f=s**2*((2-u)**2-s**2)**2*u**j
    return sum(sp.integrate(sp.integrate(f,(s,0,b)),(u,l,h)) for l,h,b in [(0,1,u),(1,2,2-u)])
m=moment(2)/moment(0)
assert m==sp.Rational(52,105)
v=m-2*sp.Rational(2,3)+1
w=(m-2*v)/(-2)
print('gap, second, product, probability correction',m,v,w,20*v+16*w-sp.Rational(4,3))
assert 20*v+16*w-sp.Rational(4,3)==sp.Rational(8,15)
