"""Truncated E², exact kinematic maximization. m=1."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=210
x,t,y=S.symbols("x t y")
P=y*(1-3*y)+t*(1-4*y)*(1-2*y)**2/4
d=x-(2*x-1)*(1-2*x*(1-x))*t/2
assert S.expand(d*d-x*x+x**4*t-t*P.subs(y,x*(1-x)))==0
assert S.expand(S.diff(P,y)-(1-6*y-2*t*(1-2*y)*(1-3*y)))==0
print('second derivative',S.diff(P,y,2).expand())
def maximum(t):
    assert t>0 and t<A('0.25')
    y=2*(1-2*t)/(6-10*t+((6-10*t)**2+48*t*(1-2*t)).sqrt())
    assert 0<y and y<A('0.25')
    return y*(1-3*y)+t*(1-4*y)*(1-2*y)**2/4,(1-(1-4*y).sqrt())/2
for ratio in (100,10000,10**18):
    L=A(ratio)
    def f(k):return k**4*maximum(k*k/L**2)[0]-L**2
    a=L.sqrt(); b=2*a
    assert f(a)<0 and f(b)>0
    for j in range(128):
        k=(a+b)/2
        if f(k)>0:b=k
        else:
            assert f(k)<0
            a=k
    k=a.union(b)
    print(ratio,'K/sqrt(m Lambda)',(k/L.sqrt()).str(17),'small fraction',maximum(k*k/L**2)[1].str(17))
