"""Fresh quadrature at fixed laboratory age cutoff. Dimensionless age H=T*(rho V_d)^(1/d)."""
import mpmath as m
m.mp.dps=66
from math import factorial
from fractions import Fraction as F
from tail import coeff, pulse
from sympy import Matrix, Rational as R,harmonic,factorial as f
def vec(n):
    return (R(1,n+1),f(2*n+2)/4**(n+1)/f(n+1)**2)
def minimal():
    b=[y/(x+y) for x,y in map(coeff,range(5))]
    M=Matrix([[r*(1+v),s,s*(1+v),1,v] for v,(r,s) in zip(b,map(vec,range(2,7)))]).T
    w=M.nullspace()[0]
    w=w/sum(w[i]*(1-b[i])*harmonic(i+3) for i in range(5))
    print('minimal moments',list(w))
    print('first gradient squared moment',sum(w[i]*pulse(1,i)/sum(coeff(i))/(i+3) for i in range(5)))
    return list(w)
def integrate(H,d,w):
    # integrate Poisson weight in z. Near z=0 all powers are integrable.
    def fn(z):
        if z<=0 or z>=H**d:return m.mpf(0)
        h=m.acosh(H/z**(m.mpf(1)/d))
        if d==2:return (z**4/24-z**5/120)*m.exp(-z)*h*10
        j=m.sinh(2*h)/4-h/2
        l=m.sinh(4*h)/32-m.sinh(2*h)/4+3*h/8
        assert len(bb)>=len(w)
        a=b=m.mpf(0)
        for i,(v,r) in enumerate(zip(w,bb)):
            f=v*z**(i+3)/factorial(i+3)
            a+=f
            b+=f*r
        return 16*m.exp(-z)*(j*m.mpc(a,b)+l*(a+b)*m.mpc(2,2)/3)
    return m.quad(fn,[0,1,8,30,min(H**d,300)])
w=minimal()
bb=[m.mpf(int(t.p))/int(t.q) for a,b in map(coeff,range(6)) for t in [b/(a+b)]]
for d in [2,4]:
    for W in ([[]] if d==2 else [w,[4620,-42625,141075,-216750,F(473200,3),F(-132160,3)]]):
        v=[m.mpf(int(a.numerator))/int(a.denominator) for a in W]
        for H in [20,200,2000,20000]:
            x=integrate(H,d,v)
            print(d,len(W),H,m.nstr(x,13))
# Improve trace deficit with windings
c=Matrix([[k**j for k in (1,2,3)] for j in (2,4,6)])
print('winding weights',list(c.inv()*Matrix([1,0,0])))
