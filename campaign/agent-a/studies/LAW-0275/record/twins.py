"""Symbolic volumetric calibration. An independent Bernstein bound controls proper time."""
import sympy as S
from math import comb
from flint import arb as R,ctx
from z3 import Real,Solver,unsat,sat
ctx.prec=140
s=S.symbols("s")
h=S.Rational(1,2); d=S.Rational(3,4)
def integ(f,x=0,y=1):
    p=S.Poly(f,s).integrate()
    return p.eval(y)-p.eval(x)
def overlap(f,v=1):
    return integ(f*(v-s)**3,0,v)
def fold(f,v=1):
    assert v>=h
    return integ(f.subs(s,2*s)*(v-s)**3,0,h)+integ(f.subs(s,2-2*s)*(v-s)**3,h,v)
def normalize(q):
    p=S.Poly(q,s)
    n=p.degree()
    b=[sum(p.nth(i)*comb(k,i)/comb(n,i) for i in range(k+1)) for k in range(n+1)]
    e=1/(2*sum(map(abs,b)))
    assert S.expand(sum(b[k]*comb(n,k)*s**k*(1-s)**(n-k) for k in range(n+1))-q)==0
    return S.expand(q*e)
def arb(x):return R(str(x))
def clock(q):
    # Jensen gap follows from a pointwise Taylor bound plus the exact first two moments.
    l=integ(q);m=integ(q*q)
    print("Lean-envelope lower",l/4-m);assert l>4*m
    lo=arb(l)/4-3*arb(m)/32*(R(2)**(R(7)/4))
    hi=arb(l)/4-3*arb(m)/32*((R(2)/3)**(R(7)/4))
    return lo,hi
def build(extra):
    print('Extra moment enforced',extra)
    a,b,c,k=S.symbols('a b c k')
    t=s**3*(1-s)**3*((s**2+a*s+b) if extra else s-a)
    t=t.subs(S.solve([overlap(t)]+([overlap(t,d)] if extra else []),[a,b] if extra else [a],dict=True)[0])
    r=s**3*(a+b*s+c*s**2+(k*s**3 if extra else 0))
    r=r.subs(S.solve([r.subs(s,1)-1,r.diff(s).subs(s,1),overlap(r)-fold(r)]+([overlap(r,d)-fold(r,d)] if extra else []),[a,b,c,k] if extra else [a,b,c],dict=True)[0])
    t=normalize(t);r=normalize(r)
    for name,p in [('T',t),('L',r)]:
        print(name,S.factor(p))
        assert [p.diff(s,i).subs(s,0) for i in range(3)]==[0,0,0]
        assert p.diff(s).subs(s,1)==0
        delta=lambda v:overlap(p,v)-(fold(p,v) if name=='L' else 0)
        assert delta(1)==0
        print('held delta / (pi/12)',delta(d))
        assert (delta(d)==0)==extra
        if not extra:
            # Poisson counts, Chebyshev at the midpoint, worst conditional error <= .05
            mus=[(1+d)**4/4+overlap(p,d),(1+d)**4/4+(fold(p,d) if name=='L' else 0)]
            print('relative to flat mean',float(4*delta(d)/(1+d)**4))
            print('sufficient trials per unit density',S.ceiling(80*max(mus)*12/(S.pi*delta(d)**2)))
    assert t.subs(s,1)==0
    lo,hi=clock(t)
    print('T relative change lower upper',lo.str(8),hi.str(8))
    print('L relative change',(arb(1+r.subs(s,1))**(R(1)/4)-1).str(8))
    assert hi<0 or lo>0
    assert r.subs(s,1)>0
build(False)
build(True)
# Venn cells shared by both metrics. A subset B, both disjoint from late exclusive C
a,b,c,u,v=[Real(z) for z in 'abcuv']
cells=[v,a-v,u-v,b-a-u+v,c-u]
C=[x>=0 for x in cells]
total=sum(cells)
for tag,rule,ans in [
 ('nonempty domain',sum(cells)>0,sat),
 ('inclusion exclusion',total!=b+c-u,unsat),
 ('A',cells[0]+cells[1]!=a,unsat),
 ('C',cells[0]+cells[2]+cells[4]!=c,unsat),
 ('B',sum(cells[:-1])!=b,unsat)]:
    z=Solver();z.add(*C,rule);check=z.check();print(tag,check);assert check==ans
