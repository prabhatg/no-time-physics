from flint import arb as A,ctx
from z3 import *
ctx.prec=175
b,d,t,s,a,x,y=Reals('b d t s a x y')
def check(name,*args):
 q=SolverFor('QF_NRA');q.add(*args)
 assert q.check()==unsat
 print(name,'unsat')
check('numerator',b==2*d,b*(1-2*t)**2+8*d*t*(1-t)!=b)
check('unique',b*(1-2*0)**2==8*d/4,b!=2*d)
check('negative',a>0,s>0,s<4+8*a,2*s>8+9*a,x>=0,y>=0,x*x*s==s-4,y*y*s==s-4-4*a,x>=3*y)
check('before',a>0,s>0,s>4+4*a,2*s<=8+9*a,x>=0,y>=0,x*x*s==s-4,y*y*s==s-4-4*a,x<3*y)
check('single',a>0,s>4+4*a,x>=0,y>=0,x*x*s==s-4,y*y*s==s-4-4*a,x<y)
check('moving',s>0,t>=0,b>=0,b*b-t==s,b*b!=s+t)
def show(x):return int((x*10**10).floor().unique_fmpz())
for L in [8,16,32,64,128,256]:
 w=[1,-3,3,-1]
 m=[A(1+i*L**2) for i in range(4)]
 def components(z):
  if z==0:return [-q.log()/(16*A.pi()**2) for q in m]
  r=[(4*q/z-1).sqrt() for q in m]
  return [(2-q.log()-2*v*(1/v).atan())/(16*A.pi()**2) for q,v in zip(m,r)]
 def val(z):return sum(i*j for i,j in zip(w,components(z)))
 b0=val(0);v=val(A(9)/4);u=val(A(199)**2/10000)
 assert b0>0 and 99*v>100*b0 and u>v
 def cut(z):return sum(k*(1-4*q/z).sqrt() for k,q in zip(w,m) if z>4*q)
 lo=4+L**2*4;hi=4+L**2*6
 assert cut(lo)>0 and cut(hi)<0
 print(L,*(show(x) for x in [b0,v,u,v/b0,u/b0,cut(lo),cut(hi)]))
