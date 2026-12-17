import solve as s
import os,math
from multiprocessing import Pool
s.mom=[s.kin(256),s.kin(512)]
for j in [-1,0,1,2,3]:s.eos(j)
constants=s.G,s.m,s.v0,s.be
def run(t):
 r,label,scale,mode,goal,cap=t
 G,m,v,b=constants
 def fac(name):return scale if name==label else 1.
 s.G=G*fac('G');s.m=m*fac('mass');s.v0=v*fac('v');s.be=b
 s.C=(s.M*s.m)**2;s.unit=s.G**4/s.C
 s.mp=10.7819495619*fac('G')**2/fac('v')
 s.gam0=s.mp**3/(64*s.pi*s.v0**2*s.m)
 s.eos.cache_clear()
 val,_=s.solve((0,(r*fac('B'),fac('c'),mode,0,0.,1.e-7,cap,goal,4.e6)))
 _,B,c,_,_,_,_,_,_,x,T,_,_,down,_,f,_,err,eta,nu,neg,j,ex,ne,steps,ceil,Tf,Y,du,ds,q,p,b,rho,h,N,*_=val
 tr,temp,en,*_=s.eos(mode)
 F=tr(b*s.C)/s.C
 entropy=(4*b-F)*s.C/(3*Tf)*math.exp(3*(N+s.be*q+.5*B*s.B0*q*q))
 srad=4/3*(106.75*math.pi**2/30)**.25*s.G**3
 return r,label,scale,mode,goal,cap,T,f,nu,neg,err,du,ds,ex,ne,Tf,Y,entropy/srad,x,h
def jobs():
 for r in [.5,1,0]:
  for mode in [0,-1,1,2,3]:yield r,'base',1,mode,10.,.08
  for a in ['B','c','mass','v','G']:
   if a=='B' and not r:continue
   for scale in [.999,1.001,.9995,1.0005]:yield r,a,scale,0,10.,.08
  if r:
   for cap in [.23,.16]:yield r,'tail',1,0,1.,cap
if __name__=='__main__':
 print('r input scale mode goal cap peak f minNu negTime err du ds exit ne Tf Y S x h')
 with Pool(5) as pool:
  for row in pool.imap(run,jobs()):
   print(*[a if isinstance(a,str) else '%.12g'%a for a in row],flush=True)
