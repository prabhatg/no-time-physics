from joint import *
from z3 import Reals,SolverFor,unsat
x,y,t,q,a,b=Reals('x y t q a b')
def no(label,*args):
 s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat
 print(label,'unsat')
no('low weight',q>0,t>=0,t<=q,2*q<t+q)
no('high tail',q>0,t>=q,x>0,y>0,x*x*t==1,y*y*q==1,x>y)
no('finite split',x>=0,y>=0,a>=0,b>=0,x*x<=a,y<=b,(x+y-b)>0,(x+y-b)**2>a)
no('positive remainder',q>0,t>0,1/(t+q)<=0)
# 1 GeV input. For saturation, M1/M0 <= largest retained endpoint
for k in [5,6]:
 for txt in ['.01','.005','.001','.0001','1e-6','1e-12','0']:
  eta=A(txt);goal=(1-eta)*Z
  mid=(electron*((solve2(k,electron,True)[1]-goal)/(4*k)).exp()).mid()
  l=mid*(1-A('1e-13'));h=mid*(1+A('1e-13'))
  gl,zl=solve2(k,l,True);gh,zh=solve2(k,h,True)
  assert zl>goal>zh
  M=l.union(h);g=gl.union(gh)
  L=(totals(cut(top,g))[1]/2+k/(3*M*M)+sum(n*moment(sample(a,r,g)) for a,r,n in visible))/Z
  # upper weight at low mass from total ratio (ignoring any positive contact)
  Y=1/(eta+1/charge(k,M,g,GeV**2,True))-1
  if eta==0:
   # M0 ≥ one new row
   h0=4*M*M
   A0=weights(h0,h0+12/g,A(2),A(0))[0]
   assert A0>0 and top(4,g)<34 and h0+12/g<34
   total=34*Z/A0
  else:total=1/eta-1
  c=4*alpha*electron*((2*Y*L).sqrt()+total/GeV)/A(1).exp()
  print('case',k,txt)
  pr('M GeV, running-1, me sqrtmoment cap, Hardy relative coefficient',M/GeV,Y,c*A(1).exp()/(4*alpha),c)
  if c<1:
   rise=c/(1-c)
   pr('binding and extra binding eV cap',rise,rise*me*alpha**2/4)
  if txt in ['.0001','.01']:
   print("single decision",c<A(1)/101)
   pr('paired k/MP',cross(k,M,g,True))
  high=1/(eta+1/charge(k,M,g,MP**2,True))-1
  X=GeV*10**8;med=1/(eta+1/charge(k,M,g,X**2,True))-1
  for label,D in [('double',(2*Y*L).sqrt()+2*high/GeV+total/MP),('alternate',(2*med*L).sqrt()+total/X)]:
   b=4*alpha*electron*D/A(1).exp()
   pr(label+' coefficient, relative and eV upper',b,b/(1-b),me*alpha**2/4*b/(1-b))
   if label=='double':assert b<A(1)/101
