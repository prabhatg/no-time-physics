import solve as b
import numpy as np,os
from math import log,exp
from concurrent.futures import ThreadPoolExecutor
for i in [0,1,-1,2]:b.eos(i)
os.chdir('..')
grid=np.genfromtxt('grid.log',names=True).view(np.recarray)
table=np.array([[0.,0,0,.5,0,0,0,.5]])
def case(r,rate,mode=0,cap=.18,goal=25.,G=1500.,i=9):
 unit=G**4/b.C
 tr,temp,en,knot,poly=b.eos(mode)
 B=b.B0*r
 def A(q):return exp(b.be*q+B*q*q/2)
 q=b.brentq(lambda q:(q if B else 3*b.be*A(q)**2*np.expm1(2*b.be*q))+(b.be+B*q)*A(q)**4*4*unit,-b.be/B if B else -1,0,xtol=1.e-25)
 if G<100:
  # Counterfactual instantaneous low dust creation with 1e−10 bath seed.
  l=log(1e-10);p0=unit*1e-10;v=0.
 else:
  p0=unit*grid.heat[i];l=log(grid.heat[i]+1.36e-12)
  v=(b.be+B*q)*A(q)**3*unit*grid.traceArea[i]*b.m/b.mp
 z=np.array([l,p0,q,v,0,0,A(q)**3*(4*p0-tr(p0*b.C)/b.C)/(3*temp(p0*b.C)),0,0])
 y=np.zeros(46);track=np.zeros((2000,22))
 n=b.f(b.AA,b.BB,knot,poly,table,len(knot),2,B,rate,0.,cap,goal,8000 if G<100 else 30000.,unit,z,y,track)
 assert n>0,(r,rate,G)
 x,peak,tp,up,down,ndown,frac,Sd,err=y[:9]
 l,p,q,vend,N,L,S,X1,X2=y[18:27]
 rho,T,F,K,D,theta,tot,h=y[27:35]
 w=q+b.be*F/(1+B*F)
 cold=(vend*vend+w*w+3*h*vend*w)/2/(A(q)**3*(4*p-F)/(3*T)*b.target)
 assert rho<1e-15*p
 return [r,rate,mode,cap,goal,G,i,cold,peak,frac,err,T,h,x,y[19+27-1],S*b.C]
def save(f,row):print(*['%.12g'%x for x in row],file=f,flush=True)
def call(t):return case(*t)
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool,open('rates.log','w') as f:
  print('r rate mode cap goal G seedIndex cold peak frac err T h x eta S',file=f)
  for row in pool.map(call,((r,g) for r in (1,.5,0) for g in np.logspace(-1,4,101))):save(f,row)
