"""Exact symbolic tests. Normalize H(0)=1 by comparison with the degree 3 polynomial."""
from z3 import *
from collections import Counter
import sympy as sy
from math import factorial
t=sy.symbols('t')
p=[sy.prod(t+j for j in range(k))/sy.factorial(k) for k in range(5)]
m=[[j.subs(t,v) for j in p] for v in [sy.S.Half,1,3*sy.S.Half]]+[[j.diff(t).subs(t,1) for j in p]]
base=[1,-9,16,-8,0];move=[-2,38,-132,160,-64]
print('rank',sy.Matrix(m).rank(),'first determinant',sy.Matrix(m)[:,:4].det())
assert sy.Matrix(m)*sy.Matrix(move)==sy.zeros(4,1)
def test(label,expect,*conditions):
 s=Solver();s.set(timeout=12000);s.add(*conditions)
 r=s.check();print(label,r,end=' ')
 if r==sat:
  x=s.model()
  assert all(is_true(x.eval(z,model_completion=True)) for z in conditions)
  print(' '.join(k.name()+'='+str(x[k]) for k in sorted(x,key=str)))
 else:print()
 n[str(r)]+=1
 assert r==expect
n=Counter()
w=Reals('w0 w1 w2 w3 w4')
C=[sum((a-b)*RealVal(str(c)) for a,b,c in zip(w,base,row))==0 for row in m]
for d in range(5):
 test('IR-degree-'+str(d),unsat if d<3 else sat,*C,*[a==0 for a in w[d+1:]],w[d]!=0)
test('degree3-unique',unsat,*C,w[-1]==0,Or(*[a!=b for a,b in zip(w,base)]))
test('degree4-complete',unsat,*C,Or(*[64*(a-b)!=-w[4]*c for a,b,c in zip(w,base,move)]))
x,y,z,a,b,c,d,u,v,s,r,k,q,f=Reals('x y z a b c d u v s r k q f')
test('compactification-gap',unsat,c>-1,x*(c+2)==c,Or(x<=-1,x>=1))
test('ratio-flat-radiation',unsat,x*x==1,140*x*x==201)
test('any-direct-moment',unsat,x!=0,140*x*x==201*x*x)
test('extra-layer-direction',sat,*C,w[4]<0,w[0]>0)
def lens(x):return 16-12*x+x**3
test('lens-ambiguity',unsat,x>=0,x<y,y<=2,lens(x)==lens(y))
test('disjoint-rival',sat,x>=2,y>x,x==2,y==3)
test('clock-affine',unsat,k>0,a<b,b<c,(k*b+u-(k*a+u))*(c-a)!=(k*c+u-(k*a+u))*(b-a))
test('density-mimic',sat,a==1,b==2,r==1,s>0,r*a**4==s*b**4)
test('redshift-breaks-copy',unsat,a==1,b==2,r==1,s>0,r*a**4==s*b**4,a==b)
test('drifting-mass-restores',sat,a==1,b==2,r==1,s>0,r*a**4==s*b**4,a==k*b)
test('same-expansion-G',sat,a==1,3*a*a==x*y,3*a*a==u*v,x>0,u>0,x!=u)
test('gain-ratio',unsat,a*b*c*d!=0,(a*c*x)*(b*d*y)*u*v!=(a*d*u)*(b*c*v)*x*y)
test('charge-cancellation',sat,x*x+y*y==1,x>0,y>0,x-x==0,y-y==0)
test('geometric-redshift-vs-drift',sat,x==1,y==2,a>0,x==a*y)
test('finite-prefix',unsat,r>=1,s>=0,s<=r-2,k>=r-1,s>=k)
test('support-slope',unsat,x>0,y>=z,r<=x*y,r>=x*z,Or(r/x>y,r/x<z))
test('oscillator-impulse',sat,a==Q(1,4),b==Q(3,4),c==-Q(3,2),d==-Q(1,2),a*d-b*c==1,a!=d)
test('oscillator-wronskian',unsat,a*d-b*c==1,d*a-b*c!=1)
test('odd-shape',unsat,x!=y,2*(x*x+y*y)==(x+y)**2)
test('clock-background',sat,x==100,y==104,k>0,k*x==y)
test('dwell',sat,x==40,y==42,q>0,2*x+q==2*y)
print('summary',dict(n))
