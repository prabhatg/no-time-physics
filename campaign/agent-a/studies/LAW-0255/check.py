from flint import arb as A,ctx
import z3 as z
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
def run(name,cond,out=z.unsat):
 s=z.SolverFor("QF_NRA");s.add(*cond);r=s.check()
 print(name,r)
 assert r==out
 if r==z.sat:print(s.model())
x,y,t,m,q,g,p,l,w,F,h=z.Reals('x y t m q g p l w F h')
run('curvature',[p>0,l<0,g>=0,32*p*l-32*g*p*p>=0])
run('returning_wave',[p<0,l<0,g==0,32*p*l-32*g*p*p>0],z.sat)
run('turning_surface',[p==0,l<0,l+p*q==0])
run('spread',[t>0,x>0,q*(1+t*x)==x,z.Or(q<=0,q>=x)])
run('shear_gap',[t>0,x>0,m>0,(m-x)*(1+t*m)+(x-m)*(1+t*x)!=t*(x-m)**2])
run('identical_trace_start',[x>0,y>0,x+y==2*m,m==1,x**2+y**2>2*m**2],z.sat)
run('radius200',[173*F>=81,F<=4*22*200**3*z.RealVal('0.0000000092')/21])
run('extra_population',[173*F>=81,F<=4*22*200**3*z.RealVal('0.0000000092')/21+h,h>0,h<1],z.sat)
run('two_rates',[x>0,y>0,x+y==2,x!=y,x*y==1])
run('loss_without_heat',[p==0,w<0,h==0,w-h==-1],z.sat)
def rows(fn):
 return [s.split() for s in Path(fn+'.log').read_text().splitlines()[1:] if s[0].isdigit()]
for prec in [128,192]:
 ctx.prec=prec
 def ball(s):return A(s,'5.1e-8')
 for i in [3,5,7]:
  a,b=rows('grid')[i-1:i+1]
  assert ball(b[15])<600 and abs(ball(a[15])-ball(b[15]))<2
  assert abs(ball(a[17])/ball(b[17])-1)<.1
  assert abs(ball(b[13])/ball(b[17])-1)<.07 and ball(b[17])>0
  assert A(b[24])<A('2.46e-12')
 for j,s in enumerate(rows('wide')[4:8]):
  assert abs(ball(s[7])-ball(s[8]))<.001 and abs(ball(s[11])/ball(s[12])-1)<.03
  assert (ball(s[3])>590 if j==3 else ball(s[3])<60)
 for s in rows('spread')+rows('refine')+rows('rescue'):
  loss=ball(s[8])
  assert abs(ball(s[22])/loss-1)<.00102
  assert ball(s[12])/loss-1>.02
  assert abs(ball(s[17])/loss-1)<.004
 for f in [A(81)/173,A(1369)/2073]:
  R=(3*f/(4*A.pi()*A('9.2e-9')))**(A(1)/3)
  print(prec,'minimum radius at upper density',R.str(10))
 assert A('5e-12')/A('10.78194')*1000<A('4.64e-10')
 # Bound energy-minus-work at every rounded sample of each final grid.
 old={};n=0
 for line in Path('paths.log').read_text().splitlines():
  row=line.split();i=int(row[0])
  E,W=A(row[14],'1e-10'),A(row[15],'1e-10')
  old.setdefault(i,E)
  assert abs(E-old[i]-W)<A('5.1e-6')
  n+=1
 print(prec,'ledger samples',n)
grid=np.loadtxt('paths.log')
for i in [1,3,5,7]:
 a=grid[grid[:,0]==i];t=a[:,1]
 tr=4*a[:,12]+2*a[:,13]-2*a[:,11]
 r=np.trapezoid(4-tr,t);phase=5.e-12/10.7819495619
 edge=np.linalg.norm(a[:,8:11],axis=1)
 print('patch',i,'area, fixed-pole normalized impulse, max offset, time-average w',r,r*phase/4,max(edge),np.trapezoid(a[:,11]-a[:,12]-a[:,13]/3,t)/np.trapezoid(a[:,14],t))
# Same central pressure, equal node priors, log width .10. Rapid values #546 spectrum.log.
for name,sk in [('rates',1),('cascade',0),('low',0)]:
 a=np.loadtxt('life/'+name+'.log',skiprows=sk)
 for G,r,R in [(1500,0,48801337015.3),(1500,.5,12.7735622346),(1500,1,.847584004807),(11,0,1.0906727046256806)]:
  b=a[(a[:,0]==r)&(a[:,5]==G)]
  if not len(b):continue
  z0=logsumexp(-50*np.log(b[:,7])**2)-np.log(len(b))
  print(name,G,r,len(b),'synthetic ln Z, delta rapid, Tmax range, S range',z0,z0+50*np.log(R)**2,*[f(b[:,j]) for j in [8,15] for f in (min,max)])
