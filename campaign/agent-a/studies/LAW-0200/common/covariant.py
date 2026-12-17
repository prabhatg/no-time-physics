from flint import arb as A,ctx
from z3 import *
ctx.prec=160
def ticks(x):return int((x*10**8).floor().unique_fmpz())
b,d,x,y,k,z=Reals('b d x y k z')
def run(name,terms,want=unsat):
 s=SolverFor('QF_NRA');s.add(*terms)
 assert s.check()==want
 print(name,want)
run('balanced unique',[b>0,d>0,x>0,(b-2*d)*x==0,b!=2*d])
run('kinetics survive',[b==2*d,d>0,x>0,Or((b+4*d)*x<=0,(b+d)*x<=0)])
run('same flat data no induced gravity',[b==2*d,d==1,4*y==1,b*(1-6*y)+d==0],sat)
run('one cone',[x>0,z>0,k>0,x*(y-k)==0,z*(b-k)==0,b!=y])
run('positive PV impossible',[x>0,b>=0,d>=0,y>=0,x+b+d+y==0])
w=[1,-3,3,-1]
for L in [8,16,32,64,128,256]:
 m=[1+j*L**2 for j in range(4)]
 for p in range(3):assert sum(a*t**p for a,t in zip(w,m))==0
 def term(p):return sum(a*t**p*A(t).log() for a,t in zip(w,m))
 I0,I1,I2=-term(0),term(1),-term(2)/2
 assert I0>0 and I1>0 and I2>0
 Z=I0/(8*A.pi()**2)
 invG=I1/(2*A.pi())
 n=round(float(8/Z))
 assert abs(8/Z-n)<.5
 print(L,*(ticks(t) for t in [I0,I1,I2,Z,invG]),n,ticks(1/(n*Z)),ticks(n*invG))
