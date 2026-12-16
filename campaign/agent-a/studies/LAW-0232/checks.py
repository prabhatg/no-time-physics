from z3 import *
import sympy as S
from flint import arb as F,acb as Z,ctx
ctx.prec=128
def test(label,ans,*constraints):
    m=SolverFor("QF_NRA")
    m.set(timeout=10000)
    m.add(*constraints)
    result=m.check()
    print(label,result)
    assert result==ans
    if ans==sat:
        h=m.model()
        assert all(is_true(h.eval(e,model_completion=True)) for e in constraints)
        print(sorted((str(i),str(h[i])) for i in h))
a,b,c,x,y,t,u,v,w=Reals('a b c x y t u v w')
test('opposite speeds rank loss',sat,u!=v,u*u==v*v,u>0,u<1)
test('unequal speed squares',unsat,u*u!=v*v,(1+u*u)*(1-v*v)==(1+v*v)*(1-u*u))
test('pressure alias',sat,x==1,y==2,x-3*a==y-3*b,a==0,b>=0)
test('scalar fake',sat,x==1,y==2,x==y-6*a,a>=0)
test('flat massive divergence',unsat,a>0,a*(x-y)==0,x!=y)
test('missing conservation',sat,a==1,a*(x-y)==1,x!=y)
test('static trace diagnostic',unsat,b>0,x==b*b*y-2*b*(a-b)*t,y==0,t==0,x!=0)
test('effective fluid mimics curvature ratio',sat,1-3*w==RealVal('.029975515421'),w>=0,w<=1)
test('two hidden fractions',sat,a>=0,b>=0,a<b,b<1,a*(1-2*a)==b*(1-2*b),a==RealVal('.1'))
test('traceless fluid optical null',unsat,x>0,3*y==x,x+y==0)
# Verify exact curvature identity in both isotropic ansatze
from evolve import state,m
for n in (0,3,4):
 for f in (0,m.mpf('.84375'),1):
    x,u,v,A,B,C,L,R=state(m.mpf('.0001'),f,n)[:8]
    for y,h,K in [(u,A,L),(v,B,R)]:
        assert abs(K-C/y**2+2/y*(1/h-1/y)*(x-C/2))<m.mpf('1e-60')
print('18 expanding identities pass')
# Independent rational interval echo counterexample
s=F('13.1779289617')
t=F('13.4100382829')
def leg(r,j,k):
    q=F('6.25')
    x=F('2.5')*r
    def term(z,d,sc=False):
        a=r*((z-q).sqrt() if z>q else Z(0,-(q-z).sqrt()))
        return ((a*a+3*a+3)*d+(0 if sc else x**4-2*x*x*(1+a)))*(-a).exp()/r**5
    return term(F(0),1)+(j*t*term(s,F(4)/3)+abs(j)*s*term(t,F(4)/3))/(t-s)+k*term(F(4),2,True)
def q(r,j,k,i):return leg(r+i,j,k)/leg(r,j,k)
for i in [1,2]:
    e=abs(q(F(1),-1,0,i)-q(F('3.223084044622682'),1,F('65.99374108225702'),i))
    print('echo discrepancy',i,e)
    assert (e<F('1e-10') if i==2 else e>F('.01'))
for g in [1e-12,1e-50,1e-60]:
    d=1.616255e-35/g**.5
    print('G radius_m mass_kg gate_s',g,d,1e-7*d*299792458**2/6.67430e-11,.8*d/299792458)
