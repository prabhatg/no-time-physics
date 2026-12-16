from itertools import product
import sympy as S
import z3 as Z
from fractions import Fraction as F

q,s,t,a,b=S.symbols('q s t a b', positive=True)
A,B=t/(t-s),s/(t-s)
u,v=1+A*q/(q+s)+B*q/(q+t),1-A*q/(q+s)+B*q/(q+t)
L=u*a+v*b
D=(4*u-1)*a/3+(4*v-1)*b/3
for eq in [4*L-3*D-a-b,v-s*t/((q+s)*(q+t)),u-v-2*A*q/(q+s),
           (u*(4*v-1)-v*(4*u-1))/3-(v-u)/3,
           (u-L/(4*L-3*D))/(u-v)-b/(a+b)]:
    assert S.cancel(eq)==0
print('exact identities passed')
def pair(q):
    s,t=F('13.1779289617'),F('13.4100382829')
    v=s*t/((q+s)*(q+t))
    return v+2*t/(t-s)*q/(q+s),v
def z(x):return Z.RealVal(str(x))
for case,goal in [('unique split',Z.unsat),('common hidden',Z.sat),('gain attack',Z.sat),('invisible at soft limit',Z.sat)]:
    u,v=pair(1)
    if case=='common hidden':v=u
    if case=='invisible at soft limit':u=v=F(1)
    x,y,g=Z.Reals('x y g')
    h=Z.Solver()
    # Reference a=b=1. Unknown slow gain for negative control.
    h.add(x>=0,y>=0,y!=1,g>0,z(u)*x+z(v)*y==z(u+v),
          g*(z(4*u-1)*x+z(4*v-1)*y)==z(4*(u+v)-2))
    if case=='gain attack':h.add(y==0)
    else:h.add(g==1)
    if case in ['common hidden','invisible at soft limit']:h.add(y==0)
    status=h.check()
    assert status==goal
    print(case,status)
    if status==Z.sat:
        vals=[F(str(h.model()[k])) for k in (x,y,g)]
        X,Y,G=vals
        assert u*X+v*Y==u+v and G*((4*u-1)*X+(4*v-1)*Y)==4*(u+v)-2
        print('witness', *(f'{float(i):.10g}' for i in vals))
def f(x):
    return f'{float(x):.8g}' if x is not None else 'pole'
print('q u v L D independent_coherence worst_relative_total worst_relative_fraction passes')
d=F('5.4')
T=1+d
for q in map(F,['.01','.1','1','10','100','1000']):
    u,v=pair(q)
    C=u**2/(u**2+(d*v)**2)
    L=u+v*d
    D=(4*L-T)/3
    err=(4*abs(L)+3*abs(D))/100/T
    frac=None
    if err < 1:
        errs=[]
        for x,y in product([F('.99'),F('1.01')],repeat=2):
            tot=4*x*L-3*y*D
            frac=(u-x*L/tot)/(u-v)
            errs.append(abs(frac*T/d-1))
        frac=max(errs)
    print(*map(f,[q,u,v,L,D,C,err,frac]),err<F('.1'),frac is not None and frac<F('.1'))
y,Omega=F('.7210138631'),F('.685')
M=y*(1/Omega-1)
dust,X,d=9*M/16,y+7*M/32,M/32
a=2
rho=dust/a**3+X
alt=(dust-4*d)/a**3+X+d+3*d/a**4
assert alt-rho==d*F(11,16)
print('density ratio increment, H ratio increment',f(alt/rho-1),f(float(alt/rho)**.5-1))
print('cold over baryon, TT third over second',f(F('.1200')/F('.02237')),f(F(2518,2586)))
q=S.Symbol('q',positive=True)
u,v=pair(q)
T=S.Rational(32,5)
f=S.Rational(27,32)
l=S.cancel((u+v*(T-1))/T)
e=S.cancel((8*l-1)/100)
w=S.cancel(l*(e-S.Rational(1,100))/((1-e)*(u-v)*f))
def roots(x):
    n,d=S.cancel(x).as_numer_denom()
    first=[]
    for p in [n,d]:
        first.append([round(float(a),9) for (a,b),_ in S.Poly(p,q).intervals(eps=S.Rational(1,10**13)) if a>0])
    return first
for label,x in [('l',l),('D/T',(4*l-1)/3),('e-.1',e-S.Rational(1,10)),('w-.1',w-S.Rational(1,10)),('e-1',e-1)]:
    print(label, 'positive roots/poles', *roots(x),'sign at .01',S.sign(x.subs(q,S.Rational(1,100))))
assert roots(e-S.Rational(1,10))==[[.314370972],[]]
assert roots(w-S.Rational(1,10))==[[.122596638,3.121469605],[29.889983691]]
for q0 in map(S.Rational,['.01','.2','1','10']):
    print('interior q, total and fraction error',q0,*[round(float(x.subs(q,q0)),9) for x in (e,w)])
