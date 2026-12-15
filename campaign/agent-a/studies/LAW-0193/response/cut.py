"""Exact polynomial continuum integral with shell delta factor, in units removing pi."""
import sympy as s
u,q,y,z=s.symbols('u q y z')
t=(1-q)*(y-(1-u)/2)
r=(1-q)*(1-y)*z
def integrate(p):
    f=s.Poly(p*(1-u*u)*(1-q)**2*(1-y)*r,u,q,y,z)
    return sum(2*c/s.Integer((a+1)*(b+1)*(d+1)*(e+1)) for (a,b,d,e),c in f.terms() if a%2==0)
m=[]
for v in [1,-r*r*((1-u*u)*q+u*u)/12,-r*r*(1-u*u)*q/12]:
    row=[s.Rational(3,2)*integrate(v*f) for f in (r,2,30*t*(t+r),2*t+r)]
    assert row[-1]==0
    print(*row[:3])
    m.append(row[:3])
a,b,c=m[0]
for u,v,w in m[1:]:
    phase=sum((x*u-a*y)/(15*a*a+x*x) for x,y in [(b,v),(c,w)])
    print(phase)
