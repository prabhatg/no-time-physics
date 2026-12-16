from atom import *
from z3 import Reals,SolverFor,unsat
y,h,t,r,u=Reals('y h t r u')
def no(label,*args):
 s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat
 print(label,'unsat')
no('cubic maximum',h>0,t>0,r>0,u>0,u*u*h*t==4*r,y>=0,
    y*(2*r-h*t*y*y/6)>4*r*u/3)
no('threshold lower',t>=4,y>=0,2*y<=1,9*t*(1-y)<8*(t*(1-y)+y*y))
no('low charge cap',t>0,t<=h,r>0,r*t>r*h)
no('moment upper',t>0,r>0,y>=0,y<1,y*y*(1-y)*t>y*y*(t*(1-y)+r*y*y))
E=electron**2
k=A(12)
L=A(80000)
C=E*L
# low part only new non-electron multiplets
lo=Z*pi/alpha*A('1e-11')*27*L
# combined old and electron surplus
T0,D0=metrics(0,electron,k)
R=atom(0,electron,k)[1:]
for n,(a,u,c,d) in zip((2,9,9),R):
 v=(1-a/u).sqrt()
 T0-=n*(u*v**3-3*a*(v.atanh()-v))/6
 D0-=at0(a,u,c,d)
fixed=k*B+D0-k*T0
pr('split t, low cap, fixed',C,lo,fixed)
for j in range(3):
 total=lo+fixed
 for n,r in ((2+j,A(1)),(9,A(4)/9),(9,A(1)/9)):
  U=4*r/k
  assert U>C
  total+=n*(2*r*(U/C).log()+8*r/3)
 pr('upper '+str(j),total,total/Z)
 assert (total<Z)==(j<=1)
for j in (2,3,4):
 # use actual solved mass intervals for bounds
 d=opt(j,electron)[1]
 center=(electron*((d-Z)/(4*(7+j))).exp()).mid()
 x=center*(1-A('1e-13'));y=center*(1+A('1e-13'))
 assert opt(j,x)[1]>Z>opt(j,y)[1]
 M=x.union(y)
 g=opt(j,x)[0].union(opt(j,y)[0])
 U=atom(j,M,g)[1:]
 slope=sum(moment(row) for row in U)
 ratio=A('206.7682830')
 for tag,mass in [('electron',electron),('muon',electron*ratio)]:
  # x in [0,.95], replace t/(t+Q) by minimum on this subinterval
  a=4*M*M;xi=A('.95')
  up=alpha/pi*mass**2*slope/(3*Z)
  down=up*xi**3*a/(a+mass**2*xi**2/(1-xi))
  pr('extra '+str(j)+' '+tag,down,up)
