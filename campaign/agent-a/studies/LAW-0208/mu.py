from atom import *
from z3 import Reals, SolverFor,unsat
t,y,c,b,h,u=Reals('t y c b h u')
def no(name,*args):
 s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat
 print(name,'unsat')
no('cut',t>0,c>0,h>0,t<=h,1-(h+c)/(t+c)>0)
no('low integrand',t>h,h>0,c>0,(1-(h+c)/(t+c))>1-h/t)
no('magnetic',t>0,b<1,b>0,0<=y,y<=b,y*y*(1-b)>b*b*(1-y))
no('positive surplus',t>=0,c>=0,u>=0,u<=1,u**3*c<0)
xi=A('.98');C=xi**2/(1-xi)
H=A(4000);E=(electron*A('206.7682830'))**2
G=A(12)
eps=A('2e-9')
penalty=(H+C)*Z*pi/alpha*3/xi**3
def high(n,r):
 U=4*r/G
 assert H*E<U
 return n*(2*r*((U/(H*E)).log()-1+H*E/U)+8*r/3)
def charged(m,g):
 a=4*m*m
 u=(g*a+8+((g*a+8)**2+16*g*a).sqrt())/(2*g)
 return a,u,A(2),-A(2)/3
def stress(v):
 a,u,_,_=v;y=(1-a/u).sqrt()
 return (u*y**3-3*a*(y.atanh()-y))/6
def known(ms,G):
 T,D=totals(cut(top,G))
 for m in ms:
  x=charged(m,G)
  T+=stress(x);D+=at0(*x)
 return D+G*(B-T)
single=[electron]
three=[electron,electron*A('206.7682830'),electron*A('3477.23')]
for ms in [single,three]:
 for k in range(1,6):
  base=known(ms,G)+high(3-len(ms)+k,A(1))+high(9,A(4)/9)+high(9,A(1)/9)
  pr('leptons k cap cap/Z minimum-moment '+str(len(ms))+' '+str(k),base+eps*penalty,(base+eps*penalty)/Z,(Z-base)/penalty)
def tri(k,M,g):
 light=[(4*M*M,4*M*M+12*r/g,2*n*r,A(0)) for n,r in ((k,A(1)),(9,A(4)/9),(9,A(1)/9))]
 return [charged(m,g) for m in three],light
def metrics3(k,M,g):
 leptons,light=tri(k,M,g)
 T,D=totals(cut(top,g))
 for n,v in zip([1,1,1,k,9,9],leptons+light):
  T+=n*stress(v);D+=at0(*v)
 return T,D
def opt3(k,M):
 gg=solve(lambda x:B-metrics3(k,M,x)[0],1,128,135)
 return gg,metrics3(k,M,gg)[1]
for k in [2,3,4]:
 z=opt3(k,electron)[1]
 m0=(electron*((z-Z)/(4*(5+k))).exp()).mid()
 x=m0*(1-A('1e-13'));y=m0*(1+A('1e-13'))
 gl,zl=opt3(k,x);gh,zh=opt3(k,y)
 assert zl>Z>zh
 gg=gl.union(gh); M=x.union(y)
 lep,light=tri(k,M,gg)
 pr('three root M/e, GeV, g, margins '+str(k),M/electron,M/electron*me/10**9,gg,zl-Z,zh-Z)
 for v in (electron,three[1]):
  slope=sum(moment(v0) for v0 in light)
  a=4*M*M
  up=alpha/pi*v**2*slope/(3*Z)
  low=up*xi**3*a/(a+v**2*C)
  pr('extra one loop lower, upper',low,up)
 pr('binding bound',2*alpha**2*electron**2*(sum(moment(r) for r in light+lep)+totals(cut(top,gg))[1]/2)/Z)
