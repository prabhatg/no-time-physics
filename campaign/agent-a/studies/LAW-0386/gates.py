"""Finite algebraic challenges to claims, external proofs supply the analytic premises."""
from z3 import *
from collections import Counter
a,b,c,d,e,f,g,h,k,m,p,q,r,s,t,u,v,x,y=Reals("a b c d e f g h k m p q r s t u v x y")
counts=Counter()
def check(name,expect,*args):
 sol=Solver();sol.set(timeout=12000);sol.add(*args)
 v=sol.check()
 assert v==expect,(name,v)
 print(name,v)
 if v==sat:
  w=sol.model()
  assert all(is_true(w.eval(z,model_completion=True)) for z in args)
 counts[str(v)]+=1
w=[1-2*a+4*b,-9+38*a-156*b,16-132*a+944*b,-8+160*a-2072*b,-64*a+1920*b,-640*b]
def P(x):
 f=1;z=w[0]
 for j in range(1,6):
  f=f*(x+j-1)/j
  z=z+w[j]*f
 return z
for i in [1,2,3]:check('IR'+str(i),unsat,P(Q(i,2))!=0)
check('repair-positive',unsat,k>=1,h+k*If(h<0,-h,0)<0)
check('threshold',unsat,k<1,h<0,h+k*(-h)>=0)
check('minimality',unsat,x>=0,h+x>=0,x<If(h<0,-h,0))
check('nonunique',sat,h==-2,k==2,h-k*h>0)
check('IR-repair',unsat,k>=1,a>=0,x*(1+k*a)==1+k*a,x!=1)
check('pick',unsat,s>0,y>0,x*(t*t+y*y)==s*y,x<=0)
check('pole',unsat,x>0,m>=0,x+m==0)
check('inverse-sign',unsat,y>0,r*(x*x+y*y)==-y,r>=0)
check('two-mode-detector',unsat,p>=0,q>=0,p*(a*a+b*b)+q*(c*c+d*d)<0)
check('diagonal-bug',sat,a>0,a==1,e==Q(1,2),2*e*a-2*a<0)
check('commuting-phase',unsat,a*a+b*b==1,(a*x-b*y)**2+(a*y+b*x)**2!=x*x+y*y)
check('pair-order',unsat,d>0,d<x,x<y,(2*x-d)*(y-d)<=(2*y-d)*(x-d))
check('clock-drift',sat,x==2,y==1,a>0,x*a==y)
check('equal-ratio',unsat,x*y*a*b!=0,x*a*y*b*u==x*b*y*a*v,u!=v)
check('near-disjoint',sat,s==2,t==3,s>=2,t>=2,s!=t)
check('discontinuity-failure',unsat,h<0,s>0,g*s==h,g>=0)
check('higher-sector-rival',sat,h>0,h==1,k==3,h+k*0==h)
check('three-sigma',unsat,9*s>1,3*s<=Q(1,3))
check('scale-degeneracy',sat,x==1,y>0,y!=x,a==1,b>0,a*x*x==b*y*y)
print(dict(counts))
