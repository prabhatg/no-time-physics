from itertools import product
from collections import defaultdict
from z3 import *
import fractions
F=fractions.Fraction
def test(label,*args,want=unsat):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==want
 print(label,want)
x,y,z,u,w,t,c,v,b=Reals('x y z u w t c v b')
test("contact",x>0,u>0,y*(x+4*u)==4*x,y>=4)
test('bare Maxwell changes asymptote',c>0,v>0,w>0,x>0,w*(x+c*v)==1,w*x<1/100,want=sat)
test('path product',0<=x,x<=1,0<=y,y<=1,x<=c,0<c,c<=1,x*y>c)
test('sum of layers',w>0,w<1,t>0,z*(1-w)==w,t==1+2*z,(1-w)*t!=1+w)
test('cross collision',z>=0,t>=0,x>=0,x<=z*t,x*x>x*z*t)
test('shell',x>=1,Or((2*x+1)**4-(2*x-1)**4!=64*x**3+16*x,64*x**3+16*x>80*x**3))
test('first tail moment',x>0,y>0,w>=0,b>0,x*y>4*w,x*b>=x*y,x*b/2<=2*w)
test('calibration crossing',x>=y,t<=c,v<=c,b>0,w>0,w*b>4*c,x-y>=b*w/2,x-t<=y+v)
test('rotation identity',x*x+y*y==1,x*y==0,x**4+y**4!=1)
test('decoupled control',x==1,y>0,x>y,y<1,want=sat)
def edge(a,b):
 k=tuple(sorted((a,b)))
 return k, 1 if a<b else -1
def shift(a,k):
 return tuple(x+(1 if k>0 else -1)*(i==abs(k)) for i,x in enumerate(a,1))
steps=[j for j in range(-4,5) if j]
p=(0,0,0,0)
classes=defaultdict(list)
for i,j in product(steps,repeat=2):
 h=shift(p,i);k=shift(h,j)
 classes[k].append(dict([edge(p,h),edge(h,k)]))
n=0
for q,paths in classes.items():
 if len(paths)==2:
  a,b=paths
  assert set(a).isdisjoint(b)
  for J in range(-6,7):
   for s in (-1,1):
    assert (F(1,2)**(J*J)+F(1,2)**((J+s)**2))/2<=F(3,4)
  n+=1
assert n==24
print('turns',n*2,'nonturns',64-n*2)
# Exact transfer enumeration for an independent scalar Green recurrence
for h in [F(1,16),F(1,128)]:
 # choose mass yielding a rational temporal ratio
 r=1-h;m2=(1-r)**2/(h*h*r);g=h*h*r/(1-r*r)
 D=lambda n:g*r**abs(n)
 for i in range(-11,12):
  assert (2+h*h*m2)*D(i)-D(i-1)-D(i+1)==h*h*(i==0)
 for n in range(12):
  corr=sum(D(i)*D(n-i) for i in range(n+1))+2*D(0)*D(n)*r*r/(1-r*r)
  assert corr==g*D(n)*(n+(1+r*r)/(1-r*r))
print('exact free recurrences 46, pair convolutions 24')
# Rational independent support bounds via 1<=sqrt(u/(u−1)); tolerate floor rounding
for line in open('moments.log'):
 if not line.startswith('sum'):continue
 L,j,t,n,Z,q,C=map(int,line.split()[1:])
 assert 0<F(C,10**10)<1
 # rho<=regulator only, tail from u>=2 gives sqrt(1-1/u)>2/3
 upper=F(4*L*L,j-4)
 lower=F(2,3)*(upper-1)
 assert 2*F(31415,10000)**2/(n*upper)<F(C+1,10**10)
 assert 2*F(31416,10000)**2/(n*lower)>F(C,10**10)
print('18 independent static floor brackets')
