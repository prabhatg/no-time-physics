from flint import arb as R,ctx
from z3 import *
a,b,c,d,e,u,x,y,z,r,s=Reals('a b c d e u x y z r s')
def query(name,goal,*expr):
 q=SolverFor('QF_NRA');q.add(*expr)
 result=q.check();assert result==goal
 print(name,result)
 if goal==sat:print(q.model())
query('rate',unsat,r>0,u*u<=r*(r+2*s),-2*u*a*b-2*s*a*a>r*(a*a+b*b))
query('unpriced',sat,r>0,s>0,u*u>r*(r+2*s),-2*u*a*b-2*s*a*a>r*(a*a+b*b))
query('virialCold',unsat,b<=.82,c>=-.02,4*(1-b)+c<=.69)
query('exit',sat,b>.95,b<1,c>=-.02,c<=.02,4*(1-b)+c<.1)
query('energyShare',unsat,0<=a,a<=1.4e-9,x>=.00569,x<=a)
query('sameEnergy',sat,a>0,b>=0,c>0,d>0,a+b+c==1,d+x+y==1,x>=0,y>0,4*c-2*a+2*b<1,4*y-2*d+2*x>2)
query('pressureAlias',sat,a>=0,b>=0,a+b<=1,c>=0,d>=0,c+d<=1,6*a+2*b==6*c+2*d,a>c+.2)
query('lossSign',unsat,x>0,e>0,32*x*e<=0)
for bits in (128,192):
 ctx.prec=bits
 mi=R('10.7819495619')
 for k in ['.02','.8','1.6']:
  seed=(mi*R(k)/1500)**4/(8*R.pi()**2)
  print(bits,k,seed.str(10),(R('.00569')/seed).log().str(10))
  assert seed<R('2.22e-10')
 assert R('.00569')/R('1.36e-9')>4100000
 # Piecewise Darboux enclosure of the incoming and outgoing separatrix area
 total=R(0)
 top=R(2).sqrt().sqrt()
 for lo in [R('.25'),R(1)]:
  h=(top-lo)/16384
  for j in range(16384):
   t=lo+(R(j)+R('.5','.5'))*h
   # factorization 2-t^4=(top-t)(top+t)(top²+t²)
   a=(top-t)*(top+t)*(top**2+t**2)
   if not a>0:p=R(0,t.upper()**2*a.upper().sqrt()/4)
   else:p=t*t*a.sqrt()/4
   total+=32*h*p
 print('area',bits,total.str(10))
 assert total>R('5.731') and total<R('5.735')
