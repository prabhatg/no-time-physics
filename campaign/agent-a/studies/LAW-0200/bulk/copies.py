from running import *
from z3 import *
k=Real('n')
s=SolverFor('QF_LRA');s.add(k>=1)
for row in csv.reader(open('cert.csv')):
 W,L,b,q,*ticks=map(int,row)
 if L!=4*W or q>8:continue
 z,Z,M,T,C,tw,K,H,v,R,U,*_=map(interval,ticks[::2],ticks[1::2])
 p=A(W*q)/L;arg=p*A.pi()/W
 N=round(float(4/K));assert abs(4/K-N)<.5
 Y=Z*(arg.sin()/arg)**2
 work=1/(4*N*p*p*Y)
 target=1/(2*p*p*(8-2*N*prediction(p)))
 print('work',W,N,q,*out(work),*out(work/target),gate(work/target,1))
 if q==1:
  assert gate(4/(N*K),1)
  if W in [16,64]:
   lo,hi=ticks[12:14]
   s.add(99*k*lo<=400*10**10,101*k*hi>=400*10**10)
assert s.check()==unsat
print('common count',s.check())
