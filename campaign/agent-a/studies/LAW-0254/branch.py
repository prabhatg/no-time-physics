import solve as b
import numpy as np
import os,sys
from math import log,sqrt,exp,pi
from scipy.integrate import quad
from concurrent.futures import ThreadPoolExecutor
for i in [0,1,-1,2]:b.eos(i)
os.chdir('..')
G=b.G
tr,temp,en=b.eos(0)[:3]
def load(s):return np.genfromtxt(s+'.csv',delimiter=',',names=True).view(np.recarray)
fast=load('rapid');paths=load('path');grid=np.genfromtxt('grid.log',names=True).view(np.recarray)
for t in [131.7,159.5,170,.155,.005]:
 print('threshold',t,en(t)/G**4)
def cumulative(y,g):
 return 32*quad(lambda y:g*y**8*sqrt(2-y**4)/4,0,y)[0]
for g in [.3,b.gam0*b.m/b.mp]:
 print('QCD_y',g,b.brentq(lambda y:cumulative(y,g)-en(.155)/G**4,0,1))
for series,i in [(paths,9),(fast,0)]:
 u=series[series.id==i]
 extra=cumulative(u.y[0],.3 if series is fast else b.gam0*b.m/b.mp)
 Q=(u.Q+extra)*G**4
 T=temp(Q);F=tr(Q)/G**4
 w=(u.K-u.D/3-u.U+(Q/G**4-F)/3)
 area=np.trapezoid(4-(4*u.U+2*u.D-2*u.K+F),u.t)
 print('end',i,T[-1],w[-1],area,'up170',u.t[T>=170][0] if max(T)>=170 else 'none')
 for j in [-10,-2,0,10,100,150]:
  h=np.argmin(abs(u.t-j))
  print('path',i,*['%.8g'%x for x in (u.t[h],w[h],T[h],u.Q[h],(4*Q[h]-F[h]*G**4)/(3*T[h]))])
print('independent D velocity estimate',-grid.centerArea[9]*b.m/b.mp)
# Cold dust closure K=D=.5. Zero-momentum decay heat rate Γ/m.
table=np.array([[0.,0,0,.5,0,0,0,.5]])
def case(job):
 r,rate,mode,cap,i,fac=job
 unit=b.unit*fac**4
 tr,temp,en,knot,poly=b.eos(mode)
 B=b.B0*r
 def A(q):return exp(b.be*q+B*q*q/2)
 q=b.brentq(lambda q:(q if B else 3*b.be*A(q)**2*np.expm1(2*b.be*q))+(b.be+B*q)*A(q)**4*4*unit,-b.be/B if B else -1,0,xtol=1.e-25)
 if rate<0:
  u=fast[fast.id==i];Q=u.Q*(G*fac)**4
  F=np.where(Q>=tr.x[0],tr(Q)/b.C/unit,0.)
  area=np.trapezoid(4-4*u.U-2*u.D+2*u.K-F,u.t)
  l=700.;p0=unit
 else:
  area=grid.traceArea[i];p0=unit*grid.heat[i];l=log(grid.heat[i]+1.36e-12)
 v=(b.be+B*q)*A(q)**3*unit*area*b.m/b.mp
 z=np.array([l,p0,q,v,0,0,A(q)**3*(4*p0-tr(p0*b.C)/b.C)/(3*temp(p0*b.C)),0,0])
 y=np.zeros(46);track=np.zeros((2000,22))
 n=b.f(b.AA,b.BB,knot,poly,table,len(knot),2,B,max(0,rate),0.,cap,10.,30000.,unit,z,y,track)
 assert n>0
 x,peak,tp,up,down,ndown,frac,Sd,err=y[:9]
 l,p,q,vend,N,L,S,X1,X2=y[18:27]
 rho,T,F,K,D,theta,tot,h=y[27:35]
 w=q+b.be*F/(1+B*F)
 cold=(vend*vend+w*w+3*h*vend*w)/2/(A(q)**3*(4*p-F)/(3*T)*b.target)
 return r,rate,mode,cap,i,fac,area,v,peak,down,frac,err,T,cold,S*b.C
def jobs():
 for r in [0,.5,1]:
  for rate in [-1,.1,1,10]:
   for step in [.18,.09]:yield r,rate,0,step,0 if rate<0 else 9,1
   for i in ([1,2] if rate<0 else [10,11]):yield r,rate,0,.09,i,1
  for mode in [-1,1,2]:yield r,-1,mode,.09,0,1
  for f in [.9999,1.0001]:
   yield r,-1,0,.09,0,f
   if r:yield r*f,-1,0,.09,0,1
with ThreadPoolExecutor(4) as pool,open('cold.log','w') as f:
 print('r rate mode step id Gfactor area velocity peak down frac error T cold S',file=f)
 for row in pool.map(case,jobs()):print(*['%.12g'%x for x in row],file=f,flush=True)
for G0 in [11,10.810429]:
 T=float(temp(G0**4));ff=tr(G0**4)/G0**4
 print('low',G0,T,ff,(1-ff/4)*G0**4/b.C*T/b.target)
