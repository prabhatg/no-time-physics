"""Work test confined strictly inside the duration-2 diamond."""
from kernel import h,d,sp,poly
import numpy as np
s=sp.cancel(-sp.Rational(2,3)*(sp.diff(h,d,2)+2*sp.diff(h,d)/d))
S=poly(s)
assert S(0)==9
# Rational Bernstein coefficients over [0,1/7]
x=sp.Symbol('x');n=sp.degree(s,d)
a=sp.Poly(sp.cancel((1+x)**n*s.subs(d,x/(7*(1+x)))),x)
v=[a.nth(i)/sp.binomial(n,i) for i in range(n+1)]
print('Bernstein bounds',min(v),max(v));assert min(v)>7 and max(v)==9
b=1/4; eta=1/1024; T=1/32
nodes,weights=np.polynomial.legendre.leggauss(20)
def work(N):
    lam=N/16;a=np.sqrt(lam)/np.pi**1.5
    def slope(t):
        r=t*(1+nodes)/2
        u=t*t-r*r
        y=t*t*S(t/b)-4*lam*t*t/2*(weights@(r*r*u*S(r/b)*np.exp(-lam*u*u)))
        return 4*np.pi*a*y/(b*b)
    # Two identical rectangular pulses, opposite signs. The distribution of
    # their time differences is triangular. Each self integral has half weight.
    u=eta*(1+nodes)
    def avg(f):
        return weights@np.array([(2*eta-r)*(f(r)+f(-r)) for r in u])/(4*eta)
    own=avg(lambda u:slope(abs(u)))
    cross=avg(lambda u:slope(T+u))
    assert own-cross < 0
    print(N,*('%.10g'%x for x in (own,cross,own-cross)))
print('N sum_of_self cross net_work')
for n0 in (128,512,2048,8192,32768):work(n0)
