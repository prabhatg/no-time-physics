"""Exact reals unless otherwise noted. Check isolated claims and replay pinned witnesses."""
from z3 import *
from collections import Counter
n=Counter()
def test(name,want,*a):
 s=Solver();s.set(timeout=15000);s.add(*a);out=s.check();n[str(out)]+=1
 print(name,out,end=' ')
 if out==sat:
  m=s.model()
  assert all(is_true(m.eval(z,model_completion=True)) for z in a)
  print(' '.join(k.name()+'='+str(m[k]) for k in sorted(m,key=str)))
 else:print()
 assert out==want
e,p,q,r,d,h,k,u,v,x,y,a,b,t,z,w,g,l=Reals('e p q r d h k u v x y a b t z w g l')
inter=[e>0,e<1,p>=e,p<1]
test('retained-chain-link',unsat,*inter,(1-p)+p*(1-e/p)!=1-e)
test('retained-chain-BD',unsat,*inter,(1-p)+p*(1-10*e/p+e/p)!=1-9*e)
test('sharp-BD-rebuild',sat,p==1/2,(1-p)+p*(-8)!=-8)
test('path-vs-delete',sat,e==1/4,p==1/2,x==1-9*e,x!=1)
test('positive-variance-not-exact',unsat,*inter,81*e*e*(1-p)/p<=0)
test('absolute-diagonal',unsat,*inter,d>0,d/p==d)
test('pair-SJ-noise',unsat,e>0,e<1,q>0,2*q*q==1,2*(1-e)+q*e<=1-e)
test('unweighted-nonpositive',sat,e==1/4,e*e<1)
test('pole',unsat,x>0,y>x,d>=0,x/(x+d)>y/(y+d))
test('cone',unsat,x>=0,y>=0,t>0,u>0,x*x==t*t-u/4,y*y==t*t-u,8*t*(x-y)<3*u)
test('gain-rival',sat,g>0,g*740599==893443)
test('detector-unique',unsat,a==1+3*h+d,b==12*h,a==1+3*k+w,b==12*k,d!=w)
test('range-offset-copy',sat,d==1/50,h==1/100,r==1+d,1+d+3*h==r+3*h)
test('echo-dwell',sat,x==42,y==40,t>=0,2*x==2*y+t)
test('clock-rate',sat,t>0,100*t==104)
test('time-spacing',unsat,p>0,t>0,r>0,p*r**4==p*t**4,t!=r)
test('density-scale',sat,t==2,p>0,p*t**4==1)
test('hidden-layer',sat,e==1/10,1+e*w==18/25)
test('two-rules',unsat,e>0,1-e==1-9*e)
test('two-baths',unsat,p>0,q<1,w>v,v*(1-p)+p*w*(1-q)==v*(1-p*q))
test('charge-cancellation',sat,x*x+y*y==1,x==0,y>0,x-x==0,y-y==0)
test('stable-and-decaying',unsat,g==0,g*g>0)
test('residual-power',unsat,p>0,q>0,p!=q,p*r**10==1,q*r**10==1)
test('positive-cap',unsat,a>=0,b>0,a>=b,a==0)
print('summary',dict(n))
