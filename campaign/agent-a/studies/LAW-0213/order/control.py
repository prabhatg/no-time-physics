from z3 import *
from flint import arb as A,ctx
ctx.prec=192
def test(name,*constraints,ans=unsat):
 s=SolverFor('QF_NRA')
 s.add(*constraints)
 print(name,s.check())
 assert s.check()==ans
x,t,u,v,r,q,A1,B,e,f,g=Reals('x t u v r q A1 B e f g')
test('boost invariant',(5*t+3*x)**2-(3*t+5*x)**2!=16*(t*t-x*x))
test('future retained',t>0,t*t>=x*x,5*t+3*x<=0)
# Two endpoint boosts u,v with z=exp(eta). q z_far = r z_near at each tag.
test('relay preserves rapidity width',r>0,q>0,u>0,v>0,q*A1==r*u,q*B==r*v,A1*v!=B*u)
test('independent lapse and scale',r>0,q>0,e>0,f>0,r*q==1,e==q**4*f,
      e*(r*x)**4!=f*x**4)
test('unlabelled unequal boost rival',r==2,q==1,u==1,v==2,r*u==q*v,r!=q,ans=sat)
# Endpoint y-tag drift can hide transverse distance.
test('arm rival',t==5/6,x==2/3,u>0,v==1,t*t-x*x==u*u-v*v,ans=sat)
test('expected lapse ratio',r>0,q>0,g>0,q**4==16*r**4,q!=2*r)
test('thermal inference',r>0,q>0,e*r==g,f*q==g,f>0,e>0,r<q,f>=e)
def ticks(label,x):
 print(label,x.str(13))
N,F,D,X=map(A,(535,8184,11494,78))
l=(F/N).sqrt().sqrt()
a=((D/N).sqrt()-4).sqrt()*(1-(X/N).sqrt()).sqrt()
assert abs(l/2-1)<A('.1') and abs(3*a/2-1)<A('.1')
ticks('frozen counts lapse',l)
ticks('frozen counts arm',a)
for e in [A(1),A(2),A(3)]:
 ticks('conditional excitation ratio near',(-2*A.pi()*e).exp())
 ticks('conditional excitation ratio far',(-2*A.pi()*e*l).exp())
