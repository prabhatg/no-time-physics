from fractions import Fraction as F
from math import prod
import sympy as s
t,Q=s.symbols('t Q')
q=[F(0),F(1,4),F(1),F(4),F(16)]
base={F(1,4):F(1),F(1):F(1,16)}
def D(m,x):return sum(w/(p+x) for p,w in m.items())
def C(m,x,y):return sum(w/((p+x)*(p+y)) for p,w in m.items())
def H(m,x,y):return sum(w*p/((p+x)*(p+y)) for p,w in m.items())
# Identifying the support via a nonnegative exposing rational function.
for gap in (True,False):
    r=1 if gap else 2
    P=(4*t-1)**r*(t-1)**2
    for total in (True,False):
        n=r+3-int(total)
        Z=prod(t+x for x in q[:n])
        coeff=[s.cancel(P/Z*(t+x)).subs(t,-x) for x in q[:n]]
        const=4**r if total else 0
        assert s.cancel(P/Z-const-sum(c/(t+x) for c,x in zip(coeff,q)))==0
        assert const*sum(base.values())+sum(c*D(base,x) for c,x in zip(coeff,q))==0
        print("gap total n, constant and coefficients",gap,total,n,const,*coeff)
        nodes=q[:n-1]
        poles=([F(1,8)] if not gap else [])+[F(1,4),F(1,2),F(1),F(2)]
        # Partial fractions of a perturbation vanishing on the measured nodes.
        res={p:prod(-p-x for x in nodes)/prod(l-p for l in poles if l!=p) for p in poles}
        if res[1]>0:res={p:-r for p,r in res.items()}
        k=min(base[p]/(-res[p]) for p in base)
        alt={p:base.get(p,0)+k*res[p] for p in poles}
        assert min(alt.values())==0 and all(j>=0 for j in alt.values())
        assert (sum(alt.values())==sum(base.values()))==total
        assert all(D(alt,x)==D(base,x) for x in nodes)
        for f in C,H:
            assert all(f(alt,x,y)==f(base,x,y) for x in nodes for y in nodes if x!=y)
        z=q[n-1]
        delta=D(alt,z)/D(base,z)-1
        assert delta!=0
        print('rival',*(str(p)+'='+str(w) for p,w in alt.items()),'extra Q, relative difference',z,delta)
print('D0 D1/4 D1 C H',*[D(base,x) for x in q[:3]],C(base,*q[1:3]),H(base,*q[1:3]))
# TT factor multiplying C in orthogonal k,p configuration.
def diff(x,y):
    u=x+y
    return u**2*prod(u-v for v in [F(1,4),F(1),F(5,4)])/1000/C(base,x,y)
assert all(diff(x,y)==0 for x in q[:3] for y in q[:3] if x!=y)
print("TT relative shift at Q=1 R=4",diff(1,4))
