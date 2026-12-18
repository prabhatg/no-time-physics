"""Exact identities for the sharp root-normal overlap region. Arb for illustrations."""
from itertools import product
import sympy as s
from flint import arb,ctx
x,a,b,c,r,p,u,v,z=s.symbols('x a b c r p u v z')
coords=x,a,b,c
S=sum(y*y for y in coords)+4*x*a*b*c
D=sum((1-y*y)*(s.diff(S,y)/2)**2 for y in coords)
# Original q,b,c of window.py become a,u,v with u+v=2bc and uv=b²+c²−1.
V=2*(1-a*a)*(a+x*(u+v))**2+(1-u*u)*(2*a*x+v)**2+(1-v*v)*(2*a*x+u)**2
Y=x+a*(u+v)
B=r*(7-a*a-u*v-x*x-2*x*a*(u+v))-3*p
def rotated(expr):
    poly,rem,mapping=s.symmetrize(expr,u,v,formal=True)
    assert rem==0
    return poly.subs({mapping[0][0]:2*b*c,mapping[1][0]:b*b+c*c-1}).expand()
assert rotated(B-r*(8-S)+3*p)==0
assert rotated(V+2*(1-x*x)*Y**2-2*D)==0
T=B**2+V+2*(1-x*x)*Y**2
assert T.subs({a:0,u:0,v:0}).expand()==((r*(7-x*x)-3*p)**2+2*x*x*(1-x*x)).expand()
print('Rotated scalar and norm, imaginary-branch fiber checked')
A=a*a+b*b+c*c
J=a*a*b*b+b*b*c*c+c*c*a*a
C=(a*b*c)**2
t=x*a*b*c
assert (D-(S-S**2+(12+4*S)*t+(2*A+4*J)*(S-A-4*t)+2*J+4*C-16*t*t)).expand()==0
bounds=[(44-8*A-16*J+64*C).subs(dict(zip((a,b,c),values))) for values in product((0,1),repeat=3)]
assert min(bounds)==12
der=(x+2*a*b*c)*s.diff(D,a)-(a+2*x*b*c)*s.diff(D,x)
G=b*c*(a*a+x*x+3-b*b-c*c-4*b*b*c*c)+a*x*(1+2*b*b+2*c*c-4*b*b*c*c)
assert (der-4*(x*x-a*a)*G).expand()==0
print('Fixed-S expansion and derivative checked. Lower bounds on sign-flip slope',bounds)
T0=(r*(1-x)*(5+x)-3*p)**2-2*(x*x-1)*(x+2)**2
assert (T.subs({a:1,u:1,v:1})-T0).expand()==0
K=9*r-3*p
assert (T0.subs(x,-2-z)-((r*r-2)*z**4-8*z**3-(6+2*r*K)*z*z+K*K)).expand()==0
v0=T0.subs({r:2,p:s.Rational(1,10),x:s.Rational(7,6)})
assert v0<0
print('Critical polynomial and left-tail signs checked. T at r=2 rho=1/10 x=7/6',v0)
# The derivative of h is strictly decreasing. Enclose the maximizer by bisection.
ctx.prec=180
for r0 in [arb(2).sqrt(),arb(3)/2,arb(2),arb(3)]:
    lo,hi=arb(1),arb(4)
    def slope(t):
        return arb(2).sqrt()*(2*t*t+2*t-1)/(t*t-1).sqrt()-2*r0*(t+2)
    assert slope(hi)<0
    for _ in range(100):
        y=(lo+hi)/2
        v=slope(y)
        if v>0: lo=y
        else:
            assert v<0
            hi=y
    y=lo.union(hi)
    critical=(arb(2).sqrt()*(y+2)*(y*y-1).sqrt()-r0*(y-1)*(y+5))/3
    print('r, maximizer, rho*',*(t.str(14) for t in (r0,y,critical)))
