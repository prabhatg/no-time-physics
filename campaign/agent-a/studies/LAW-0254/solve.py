import os,sys
sys.path.insert(0,os.path.abspath("eos"))
os.chdir("eos")
from flow import *
import ctypes as ct,sys
from scipy.integrate import DOP853
from scipy.special import roots_legendre
from concurrent.futures import ThreadPoolExecutor
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL(sys.argv[1]).traceRun
f.argtypes=[P]*5+[ct.c_int]*2+[ct.c_double]*7+[P]*3;f.restype=ct.c_int
AA=np.ascontiguousarray(DOP853.A);BB=DOP853.B
m=5.e-12;C=(M*m)**2;G=1500.;unit=G**4/C;be=1/sqrt(6);v0=1180484.28888;mp=10.7819495619
gam0=mp**3/(64*pi*v0*v0*m)
B0=C/bath()[0](bath()[2](159.5))
def kin(n):
 nodes,w=roots_legendre(n)
 u=(1+nodes)/2;t=np.pi*u**4;w=w*u**3;ss=np.sin(t)**2
 l=np.linspace(-34,25,11801)
 v=1/(1+np.exp(-l));r=v[:,None]*.5+2*np.sin(t/2)**2
 # Avoid 1 - sqrt(e) cancellation for early turns
 b=np.sqrt(1/(1+np.exp(l)))[:,None]
 r=v[:,None]/(1+b)+2*b*np.sin(t/2)**2
 norms=(r**(-.75))@w
 def coeff(k):return CubicSpline(np.arange(len(l)),k).c.T
 return np.ascontiguousarray(np.column_stack((coeff((r**(-.75)@(ss*w))/norms),coeff((r**.75@(ss*w))/norms))))
@lru_cache(None)
def eos(mode):
 if mode==3:
  ts=np.geomspace(.005,2500.,50001)
  bs=106.75*pi**2/30*ts**4
  tr,temp,en=CubicSpline(bs,0*bs),CubicSpline(bs,ts),CubicSpline(ts,bs)
 else:tr,temp,en,_=bath(0,.24) if mode==2 else bath(mode)
 return tr,temp,en,np.ascontiguousarray(tr.x/C),np.ascontiguousarray(np.column_stack((tr.c.T*[C*C,C,1,1/C],temp.c.T*[C**3,C*C,C,1])))
def launch(B,gam,bl,mode,se,cut):
 tr,temp,*_=eos(mode)
 def A(q):return exp(be*q+B*q*q/2)
 def grad(q):return q if B else 3*be*A(q)**2*expm1(2*be*q)
 def V(q):return .5*q*q if B else .75*expm1(2*be*q)**2
 q=brentq(lambda q:grad(q)+(be+B*q)*A(q)**4*4*unit,-be/B if B else -1,0,xtol=1.e-25)
 if se==2:return np.array([700.,unit,q,0,0,0,A(q)**3*(4*unit-tr(unit*C)/C)/(3*temp(unit*C)),0,0])
 delta=m*v0/G**2
 def rhs(t,z):
  loss,b,q,v,N=z
  y=exp(t);U=(1-y**4)**2;K=2*y**4-y**8-loss
  assert K>0
  a=A(q);alpha=be+B*q;h=sqrt(((unit*(1-loss)+b)*a**4+V(q)+.5*v*v)/3);j=h+alpha*v
  F=float(tr(b*C))/C if b*C>=tr.x[0] else 0.
  block=max(0,1-(temp(b*C)/bl)**2)**1.5 if bl and b*C>=tr.x[0] else 1.
  heat=2*gam*a*y**6*K*block
  s=delta*y/(a*sqrt(2*K))
  return np.array([6*j*K+heat,unit*heat-j*(4*b-F),v,-grad(q)-alpha*a**4*((4*U-2*K)*unit+F)-3*h*v,h])*s
 h=sqrt((unit*A(q)**4+V(q))/3)
 z=[2*h*delta*cut**3/A(q),0.,q,0.,0.]
 def crossing(t,z):return z[1]-eos(mode)[2](.155)/C
 res=solve_ivp(rhs,(log(cut),0),z,method='DOP853',events=crossing,atol=[1e-36,1e-39,1e-23,1e-24,1e-30],rtol=3e-11,max_step=.12)
 assert res.success
 if gam and mode==0:assert len(res.t_events[0])==1
 loss,b,q,v,N=res.y[:,-1]
 T=float(temp(b*C)) if b*C>=tr.x[0] else .005*(b*C/tr.x[0])**.25
 S=(4*b-float(tr(C*b))/C)/(3*T) if T else 0
 return np.array([log(loss/(1-loss)),b,q,v+se*be/B if se else v,0,0,S*A(q)**3,0,0])
def solve(job):
 i,(r,c,mode,bl,se,cut,cap,goal,limit)=job
 tr,temp,en,knot,poly=eos(mode)
 B=r*B0;gam=c*c*gam0
 z=launch(B,gam,bl,mode,se,cut)
 y=np.zeros(46);raw=np.zeros((2000,22))
 w=mom[cap<.12]
 n=f(AA,BB,knot,poly,w,len(knot),len(w)+1,B,gam,bl,cap,goal,limit,unit,z,y,raw)
 assert n>0,(i,n)
 x,peak,tp,up,down,ndown,frac,Sd,err,eta,nu,neg,j,ex,ne,steps,ceil,heat=y[:18]
 l,b,q,v,N,L,S,X1,X2=y[18:27]
 rho,T,F,K,D,theta,tot,h,alpha,nu2,hj,acc,source,Fp,bp,grad=y[27:43]
 a=exp(be*q+.5*B*q*q)
 power=((v*v+(q+be*F/(1+B*F))**2+3*h*v*(q+be*F/(1+B*F)))/2)
 ent=(4*b-F)/(3*T) if T else 0
 cold=power/(a**3*ent*target) if ent and not bl else -1
 mismatch=abs(complex(q,v)*np.exp(1j*x)-complex(z[2]+X1,z[3]+X2))/max(1e-30,abs(complex(q,v)))
 echeck=S/(a**3*exp(3*N)*ent)-1 if ent else 0
 vals=[i,r,c,mode,bl,se,cut,cap,goal,x,peak,tp,up,down,ndown,frac,S/Sd if Sd else -1,err,eta,nu,neg,j,ex,ne,steps,ceil,T,cold,mismatch,echeck,q,v,b,rho,h,N,z[0],z[1],z[2],z[3],z[1]*C,B,*y[43:46]]
 return vals,raw[:n]
def jobs():
 for r in (0,.125,.25,.5,1,2,4,8,16):
  for c in ((.1,.3,1,3,10) if r in [0,1] else (.3,1,3)):
   yield r,c,0,0,0,1e-7
 for r in [0,1]:
  for a in (-1,1,2):yield r,1,a,0,0,1e-7
  yield r,1,0,mp/.2,0,1e-7
  yield r,1,0,0,2,1e-7
  yield r,0,0,0,0,1e-7
 for se in [-1.e-5,1.e-5]:yield 1,1,0,0,se,1e-7
 yield 1,1,0,0,0,1.e-8
def printrow(*v):print(*['%.11g'%w for w in v],flush=True)
def main(js):
 print('id Brel c eos block seed cut step goal x Tpeak xp up down count bath dilution error eta minMass2 negTime minH exit Nexit steps qmax Tfinal cold fourierErr entErr q v b rho h N logit b0 q0 v0 rhoBath0 B x90 x10 etaLate')
 with ThreadPoolExecutor(4) as pool,open('path.csv','w') as file:
  print('id,x,N,rho,b,T,q,v,h,j,alpha,mass2,theta,F,heat,acc,S,X1,X2,total,logit,K,D',file=file)
  for vals,raw in pool.map(solve,enumerate(js)):
   printrow(*vals)
   if vals[1] in (0,1) and vals[2]==1 and vals[3]==vals[5]==0 and vals[7]<.12 and vals[6]==1.e-7:
    for row in raw:print(int(vals[0]),*['%.11g'%x for x in row],sep=',',file=file)
if __name__=='__main__':
 mom=[kin(256),kin(512)]
 for i in [-1,0,1,2]:eos(i)
 os.chdir("..")
 main([j+(s,10.,30000 if j[1] and not j[3] else 100.) for s in [.2,.1] for j in jobs()])
