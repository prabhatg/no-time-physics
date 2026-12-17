from joint import *
from z3 import Reals,SolverFor,unsat
u,v,r,h,y,c=Reals('u v r h y c')
s=SolverFor('QF_NRA')
s.add(u>=0,v>=u,r>=0,c>=0,h>=0,y>=0,
   c*c*(u+1)**3==r,y*y*(v+1)**3==r,y>c)
assert s.check()==unsat
print('monotone surplus unsat')
for k in [4,5,6]:
 def best(M):
  gg=solve(lambda w:B-P-cost(k,M,w)[0],1,128,110)
  return gg,cost(k,M,gg)[1]
 for eta in [A(1),A('.99')]:
  Z1=eta*Z
  center=(electron*((best(electron)[1]-Z1)/(4*k)).exp()).mid()
  l=center*(1-A('1e-11'));h=center*(1+A('1e-11'))
  gl,zl=best(l);gh,zh=best(h)
  assert zl>Z1>zh
  M=l.union(h)
  pr('ceiling k target M/GeV margins '+str(k),eta,M/GeV,zl-Z1,zh-Z1)
  if k==5 and eta==1:
   for E in [A(200),A(207)]:
    b=(1-4*(M/(GeV*E))**2).sqrt()
    s0=4*A.pi()*alpha**2/(3*E**2)*A('389379365')
    pr('GeV point pb Dirac and scalar per species',E,s0*b*(3-b*b)/2,s0*b**3/4)
 pr('cap at 100 GeV',best(100*GeV)[1]/Z)
# Split additional thresholds by 100 at the fixed magnetic assignment.
def trial(m,g):
 T,D=score(6,m,g,True)
 def row(x):
  a=4*x*x;u=a+12/g;v=(1-a/u).sqrt()
  return (u*v**3-3*a*(v.atanh()-v))/6,4*(v.atanh()-v)
 L,K=row(m)
 R,S=row(100*m)
 return T+3*(R-L),D+3*(S-K)
def opt(m):
 g=solve(lambda w:B-trial(m,w)[0],1,128,120)
 return g,trial(m,g)[1]
a=GeV*3534
z=opt(a)[1]
mid=(a*((z-Z)/24).exp()).mid()
x=mid*(1-A('1e-11'));y=mid*(1+A('1e-11'))
gl,zl=opt(x);gh,zh=opt(y)
assert zl>Z>zh
g=gl.union(gh);m=x.union(y)
pr('split mass GeV, g and margins',m/GeV,100*m/GeV,g,zl-Z,zh-Z)
def X(Q):
 def light(x):
  a=4*x*x;w=(1-a/(a+12/g)).sqrt();h=(1+a/Q).sqrt()
  return ((1+a/Q)*2*(w.atanh()-h*(w/h).atanh())-2*a/Q*(w.atanh()-w))/6
 return shear(6,m,g,Q)-3*Q/B*(light(100*m)-light(m))
for v in ['.11144850','.11144855']:
 x=A(v);Q=(x*MP)**2
 pr('split paired k/MP, p',x,X(4*Q)-4*X(Q)+3)
