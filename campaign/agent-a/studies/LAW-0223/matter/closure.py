import sympy as s
from flint import arb as A, ctx
import z3 as z
ctx.prec=192
x,d,u,v=s.symbols('x d u v')
h=1+4*u*x*d+(6*u*u+2*v)*x*x*d*d
def moments(g):
    W=s.integrate(6*x*(1-x)*g,(x,0,1))
    J=s.integrate(2*x**3*(1-x)*g*W.subs(d,d*x),(x,0,1))
    return W, J
W,J=moments(h)
assert s.expand(J-W**2*(s.Rational(1,10)+s.Rational(2,525)*(v-2*u*u)*d*d)).as_poly(d).as_dict().keys().isdisjoint({(0,),(1,),(2,)})
print('comparability expansion through order 2 verified')
P,B,F,G,M,Q,T,C,R,E=z.Reals("pi b F G M Q T C R E")
for kind in ['Maxwell','extra','no wave']:
    test=z.SolverFor('QF_NRA')
    test.add(P>0,B>0,F>=0,G>0,M>0,Q>0,T>=0,525*C==8*P*G*B**2*(F+T),12*M*R==Q*B**2*F)
    if kind=='no wave':
        test.add(F==0,R!=0)
    else:
        test.add(F>0,32*P*E*R==175*C)
        if kind=='Maxwell':test.add(T==0,E*Q!=G*M)
        else:test.add(T>0,E*Q<=G*M)
    r=test.check()
    print(kind,r)
    assert r==z.unsat
W,J=moments((1-d*x/2)**4)
def a(r):return A(str(r))
print('n width c_deficit contrast inferred/true within_1% half-visible/true')
for n in [1,2]:
    for k in range(2,10):
        w=s.Rational(1,2**k)
        gap=a((s.Rational(1,10)-J/W**2).subs(d,w))
        mass=a(1-w/2+w**2/12)
        r=1/(4*A.pi()*n)
        t=a(w)/(2*r)
        R=r**2*(1-(t.sin()/t)**2)/mass
        estimate=175*gap/(4*R)
        assert estimate.rad()<1e-25 and (abs(estimate-1)<A('.01') or abs(estimate-1)>A('.01'))
        print(n,w,gap.str(9),R.str(9),estimate.str(10),abs(estimate-1)<A('.01'),(2*estimate).str(10))
