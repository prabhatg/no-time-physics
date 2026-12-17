import sympy as s
from math import pi
p=s.Rational('.0086543123993')
c=p/(1-2*p)
y=s.Symbol('y')
X=2*c*(y**3-1)
g=3-3/y
rho=X/y**2+g
r=s.cancel((3*y-2*X+6*c*y**3)/(2*X+4*y*y*g+3*y+6*c*y**3))
D=-X+3*c*y**3*(1-r)
assert s.cancel(r-1+4*rho*y**4/(y*s.diff(rho*y**4,y)))==0
Ko=y*y/r*(3+2*D/y)
Go=r*y*y*3-4*y*r*X/3+2*y*D/3
Ke=Ko+6*c*y**4
Ge=Go+2*c*y**4*(4*r-1)
def roots(expr):
    a,b=s.fraction(s.cancel(expr))
    def isolate(P):
        return [(u,v) for (u,v),m in s.intervals(P,eps=s.Rational(1,10**15),inf=1)]
    assert not isolate(b)
    return isolate(a)
for name,expr in [('lapse',r),('Ko',Ko),('Ke',Ke),('Go',Go),('Ge',Ge),('H=m',X-3*y**2)]:
    vals=roots(expr)
    print(name,[float(u) for u,v in vals])
    for u,v in vals:
        density=float(rho.subs(y,u))
        rate=float(X.subs(y,u)/(3*u**2))**.5
        print('bracket',u,v)
        print('leaf rho, H/m, T GeV',density,rate,(30*density*float(p)*(2.435e27*.020)**2/(106.75*pi*pi))**.25*1e-9)
assert all(expr.subs(y,1)>0 and not roots(expr) for expr in [Ko,Ke,r])
assert all(expr.subs(y,1)>0 and len(roots(expr))==1 and expr.subs(y,400)<0 for expr in [Go,Ge])
assert roots(Ge)[0][1]<roots(X-3*y**2)[0][0]<roots(X-3*y**2)[0][1]<roots(Go)[0][0]
# Negative control. Using rW for W in the diagonal gives a spurious early zero.
bad=Go+4*r*y*y*(r-1)
print('incorrect extra r in odd diagonal',float(roots(bad)[0][0]))
assert bad.subs(y,2)<0<Go.subs(y,2)
