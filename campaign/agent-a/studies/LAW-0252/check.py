from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
import numpy as np
def check(label,*facts,want=unsat):
 s=Solver();s.set(timeout=10000);s.add(*facts);v=s.check()
 assert v==want,(label,v)
 print(label,v)
x,y,z,u,v,w,h,r,b,p=Reals("x y z u v w h r b p")
check('polarizations',x>-1,(1+x)**2<=0)
check('finite directions',u*u<=x*y,u*u<=3*v,x*y+2*v-u*u+(x-y)**2<=z,(x+y)**2>6*z)
check('average electric',x>=0,x<=3, x*x>3*x)
check('pointwise null rival',x*x+y*y==1,u*u+v*v==1,x*u+y*v==0,w==2,w!=0,want=sat)
check('locked still electric',x==y,x>0,z==x,(x-y)**2+4*z*z==0)
check('Wick',x>0,12*(3*x*x)!=(6*x)**2)
check('time mixing',x>0,y>0,x*100>11*(x+y),x*100<=10*(x+y))
check('brief unlocked',x>0,y>0,100*x<=10*(x+y),want=sat)
check('work bound',p>0,x>=0,y>=0,h>0,y*y<=x*h,h<=p,p*x<y*y)
check('ceiling',r>=0,r<=.051,b>=0,b<=.012,h>=.19,x*x+y*y==r*r,(1+x)*h*h+h*y==b+x*x/4)
check('hubble comparison',r>=0,r<=.051,b>=0,h>2*b+2*r,x*x+y*y==r*r,(1+x)*h*h+h*y==b*b+x*x/4)
check('norm',x*x+y*y==r*r,r>=0,r<=.051,h>=0,h<=.19,z==r*r+3*h*x*y-x**3/2,z<.67*r*r)
check('frequency gap',x==1,y==2,x*y!=1,want=sat)
check('overproduction',x>=1e9,y<=1.01,x<=y)
check('scalar budget',h>=0,b>=0,h+b==1,h>.99,b>.01)
check('phase count',x+y==2,x!=y,x>0,y>0,want=sat)
def show(*a):
 print(*[k.str(10) if isinstance(k,A) else k for k in a])
for ctx.prec in [128,192]:
 pi=A.pi();m=A('5e-12');M=A('2.435e18');g=A('.3');G=A(1500)
 D=pi**2*A('106.75')*170**4/30
 R=D*6/5
 C=3*M*M*m*m;u2=G**4/C
 show('bits D/A',ctx.prec,D/G**4)
 for N in [1,2,3,6]:
  # Average J >= rho/(2N^2) including N=1
  T=R*(-A('.2')).exp()/(4*N*N)
  for typ in ['scalar','Dirac']:
   pre=1/(8*pi**3)*(pi/pi.sinh()) if typ=='scalar' else 1/(4*pi**3)
   for r in [A('.01'),A('.005'),A('.0025')]:
    s=A(2).sqrt()*G**2/(2*M*r)
    def cost(mass):
     return (2*mass)*g*g*T*pre*(-pi*mass**2/(g*T.sqrt())).exp()/(10*s*R/5)
    assert cost(A(100))>1 and cost(A(1200))<1
    lo=100;hi=1200
    while hi>lo+1:
     mid=(lo+hi)//2
     if cost(A(mid))>1:lo=mid
     else:hi=mid
    assert cost(A(hi))<1 and cost(A(lo))>1
    assert 2*pi*100**2>g*T.sqrt()
    show('N type f/M last-excluded first-open',N,typ,r,lo,hi)
 # Non-linear gate versus soft bootstrap
 f=M*A('.0025');time=5200/m
 peak=(2*G**4*A('1e-48')).sqrt()*10**12
 z=pi*100**2/(g*peak)
 assert z>10**10
 # field variation budget at hard pole
 rate=A('10.78')**3/(32*pi*f**2)
 show('peak exponent hardDecay/GeV fraction',peak,z,rate,rate*time)
 show('nmin480 nmin5200',*[(D*64*pi*200*m/(t*9)).sqrt() for t in (480,5200)])
 # trace-free rapid transfer
 Y0=4*u2
 assert A('1.1')*Y0<A('.051') and u2<A('.012')
 assert 3*A('.19')+A('1.5')*A('.051')<A('.67')
 assert A('1.42')**2*A('.67')>A('1.33')
 I=(3*A('.012').sqrt()+A('7.5')*A('1.42')*A('.051'))/A('.67')
 Tmax=(30*G**4/(pi**2*A('106.75'))).sqrt().sqrt()
 ent=4*G**4/(3*Tmax)
 floor=A('.67')*(A('.9895')*Y0)**2*(-I).exp()*C/(4*ent*A('.4374643e-9'))
 assert floor>10**9
 show('I Tmax sudden cold floor',I,Tmax,floor)
 show('EH coeff',2*(g*g/(4*pi))**2*D/(45*1200**4))
 show('L=2um periods 4,12,40um',*[1/(1+(4*pi/L)**2) for L in (4,12,40)])
 show('dNeff at 5MeV',A('.004083496287')*A('10.75')*4/7)
 print('rounded log checks')
 for line in open('impulse.log'):
  row=line.split()
  if row[0] in ('0','1','-1') and .99<float(row[2])<=1:
   assert A(row[-1])>A('4.86e10') and A(row[-1])<A('4.90e10')
 for line in open('lock.log'):
  t=line.split()
  if t[1]=='512' and t[2]=='0':
   assert abs(A(t[6])/A(t[5])**2-A(t[3]))<A('1e-8')
for file in ('plasma','section'):
 a,b=np.split(np.loadtxt(file+'.log',skiprows=1),2)
 for t in (a,b):
  ok=t[:,9]==480
  print(file,'complete earlySection dtLimit stepLimit maxBalance completedHeat',sum(ok),sum(t[:,17]>=1) if file=='section' else 0,sum(t[:,8]==-1),sum(t[:,8]==-2),'%.7g %.7g'%(t[:,24].max(),t[ok,19].max()))
  assert t[:,24].max()<1e-5
 for col in (15,17,19):
  sel=(a[:,9]==480)&(b[:,9]==480)&(b[:,col]>1.e-35)
  err=np.abs(a[sel,col]/b[sel,col]-1)
  print('column',col,'maxErr %.7g'%max(err),'failed',a[sel,0][err>.01].astype(int))
