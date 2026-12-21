"""Exact symbolic tests. Normalize H(0)=1 by comparison with the degree 3 polynomial."""
from z3 import *
from collections import Counter
import sympy as sy
from math import factorial
t=sy.symbols('t')
p=[sy.prod(t+j for j in range(k))/sy.factorial(k) for k in range(6)]
m=[[j.subs(t,v) for j in p] for v in [sy.S.Half,1,3*sy.S.Half]]+[[j.diff(t).subs(t,1) for j in p]]
base=[1,-9,16,-8,0,0];move=[-2,38,-132,160,-64,0]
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
w=Reals('w0 w1 w2 w3 w4 w5')
C=[sum((a-b)*RealVal(str(c)) for a,b,c in zip(w,base,row))==0 for row in m]
move2=[-2*(j+1)*x+2*j*move[j-1] for j,x in enumerate(move)]
print('D2',move2)
assert sy.Matrix(m)*sy.Matrix(move2)==sy.zeros(4,1)
a,b,c,d,x,y,t,u,v,r,s=Reals("a b c d x y t u v r s")
weights=[100*z+2*f+3*g for z,f,g in zip(base,move,move2)]
print('anchor times 100',weights)
for j in range(6):
 test('IR-degree-'+str(j),unsat if j<3 else sat,*C,*[q==0 for q in w[j+1:]],w[j]!=0)
R=[q==z+a*f+b*g for q,z,f,g in zip(w,base,move,move2)]
test('complete',unsat,*C,*R[-2:],Not(And(*R)))
test('converse',unsat,*R,Not(And(*C)))
test('anchor',sat,*C,*R,50*a==1,100*b==3)
test('box-slope',unsat,5*a>=-4,20*b>=-3,20*(1+a+b)<1)
test('degree-four-intersection',unsat,*R,w[-1]==0,b>0)
test('missing-projective-face',unsat,Or(5*Abs(a)>=4,20*Abs(b)>=3),t>0,t<=1,x==t*a,y==t*b,
     Or(5*Abs(x)==4,20*Abs(y)==3),5*Abs(x)<=4,20*Abs(y)<=3,
     Not(Or(And(5*Abs(x)==4,20*Abs(y)<=3),And(20*Abs(y)==3,5*Abs(x)<=4))))
test('lip-positive-direction',unsat,t>0,x>0,c*c+d*d>0,a*d-b*c>0,
     t*(c*c+d*d)*y==x*(a*d-b*c),y<=0)
test('KL-positive',unsat,a*a+b*b>0,5*b < -6,y*(a*a+b*b)==-b,y<=0)
test('lens-injective',unsat,0<=x,x<y,y<=2,16-12*x+x**3==16-12*y+y**3)
test('singular-clock',unsat,0<x,x<y,x**8==y**8)
test('copy',sat,a==1,b==2,r==1,r*a**4==s*b**4)
test('two-epochs',unsat,a*b*x*y!=0,(a*x)*(b*y*u)==(b*x)*(a*y*v),u!=v)
test('drift',sat,a==1,b==2,r==1,s>0,r*a==s*b)
test('signed-exclusion',unsat,10000*x>=3495,3*x<1)
test('absolute-monotone-rival',sat,1000*x>=300,1000*x<=419,3*x<1)
print('summary',dict(n))
