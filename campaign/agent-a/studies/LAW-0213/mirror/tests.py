import numpy as np
from chain import chains,matrix
from z3 import Reals,SolverFor,unsat
from flint import arb,ctx
def direct(n,D,w):
 # bit order c_0,d_0,c_1,d_1...
 c=sum(1<<(2*j) for j in range(n));d=2*c
 H=np.zeros((4**n,4**n))
 for x in range(len(H)):
  k=(x&d).bit_count()
  H[x,x]=D*(1 if k in [0,n] or k%2 else 2)
  if k==0:
   sign=(-1)**sum((x&((1<<(2*j+1))-1)).bit_count() for j in range(n))
   H[x,x+d]=H[x+d,x]=-sign*D
  for j in range(n):
   if (x>>(2*j))&3 in (1,2):H[x,x^(3<<(2*j))]=w
 return np.linalg.eigvalsh(H)
for D in (16,64):
 for w in (0,2,4,6):
  raw=direct(4,D,w)
  red=sorted(e for _,d,v,g in chains(4,D,w) for e in np.linalg.eigvalsh(matrix(v,g)) for _ in range(d))
  assert np.max(abs(raw-red))<1e-10
print('Eight full 256-level comparisons agree within 1e-10')
n,r,k,w,h,x=Reals("n r k w h x")
def test(name,*args):
 s=SolverFor('QF_NRA');s.add(*args)
 a=s.check()
 print(name,a)
 assert a==unsat
test('unwanted patch',0<=r,r<=1/64,h>=1.984-64*(r+r*r/2),h<=.976)
test('origin low band',r>0,r<=1/64,k>=r-r**3/6,h>=k-32*r*r,h<=.499*r)
test('origin high band',r>=0,r<=1/64,h>=16-64*r-32*r*r,h<=14.99)
test('outside patches',x>=.999,x<=1,r>=1/64,r<=1,k*k>=r*r*x,k*k<=.0001)
test('auxiliary invisible',w>=2,h==0,k==16,x==-w,w*k+16*x!=0)
test('mirror window',w>=2,x>=0,h*h<=.0001,h*h>=w*w*x,x>.000025)
ctx.prec=160
pi=arb.pi()
assert 2*(1-(arb(1)/64).cos())>arb('.0001')
print('free outside lower bound', (2*(arb(1)/128).sin()).str(13))
