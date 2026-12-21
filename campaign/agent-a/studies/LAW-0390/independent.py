"""Independent validation from #389 formulas. Width None means free amplitude."""
import numpy as np
import scipy.special as sp, scipy.integrate as it, scipy.linalg as la
from math import sqrt,exp,log,pi
np.set_printoptions(precision=14)
data=np.loadtxt('desi_mean.txt',dtype=str,skiprows=1)
z,y = data[:,:2].astype(float).T
k=data[:,2]
zz=np.unique(z)[::-1]
C=np.loadtxt('desi_cov.txt')
# Remove null directions directly in inverse covariance
B=np.column_stack([(k=='DV_over_rs')*1.,np.where(k=='DM_over_rs',np.log1p(z),np.where(k=='DH_over_rs',1/(1+z),0.))])
A=np.linalg.inv(np.linalg.cholesky(C))
P=la.null_space((A@B).T).T@A
def weight(mu,P):
 Y=y@P.T
 D=mu@P.T
 norm=np.sqrt(np.sum(D**2,axis=1))
 proj=D@Y/norm
 chi=np.sum((Y-proj[:,None]*(D/norm[:,None]))**2,axis=1)
 lo=22*norm-proj;hi=38*norm-proj
 p=0.5*np.where(lo>0,sp.erfc(lo/np.sqrt(2))-sp.erfc(hi/np.sqrt(2)),sp.erfc(-hi/np.sqrt(2))-sp.erfc(-lo/np.sqrt(2)))
 W=np.sqrt(2*pi)*p*np.exp(-.5*chi)/(16*norm)
 M=38*sqrt(2*pi)/16/(np.linalg.norm(Y)-6)
 return W,M
def pack(D,H):
 ii=np.searchsorted(-zz,-z)
 return np.where(k=='DM_over_rs',D[:,ii],np.where(k=='DH_over_rs',H[:,ii],np.cbrt(D[:,ii]**2*H[:,ii]*z)))
def E(z):return 1/sqrt(.315*(1+z)**3+.685)
base=pack(np.array([[it.quad(E,0.,x)[0] for x in zz]]),np.array([[E(x) for x in zz]]))
for p in [P,A]:print('base',len(p),'Z %.10g bound %.8g'%(weight(base,p)[0][0],weight(base,p)[1]))
def evolve(n,steps,s,amplitude=1.,random=False):
 r=np.random.default_rng(s)
 a=.25
 # eta=1 exactly, F_j=I_j / j!
 J=np.repeat(np.array([a**4*40320/sp.factorial(9+j) for j in range(4)])[:,None],n,axis=1)
 S=np.zeros(n)
 width=amplitude if amplitude is not None else r.uniform(0.,1.4419034168,n)
 if random:S=np.sqrt(J[-1]*8*pi)*r.normal(size=n)*width
 X=np.zeros(n)
 prev=np.zeros((15,n))
 tags=np.r_[a,1/(1+zz),1.]
 for i in range(9):
  if i<8:dl=np.log(tags[i+1]/tags[i])/steps
  for b in range(steps if i<8 else 1):
   E2=1/a**3+S/(24*pi*J[-1])
   keep=E2>0
   if not np.all(keep):
    S,X,J,prev,E2=S[keep],X[keep],J[:,keep],prev[:,keep],E2[keep]
    if amplitude is None:width=width[keep]
   H=1/np.sqrt(E2)
   if b==0 and i:prev[i-1]=X
   if b==0 and 0<i<8:prev[7+i]=H
   if i==8:break
   ep=dl*H/a
   X+=ep
   density=a**4*exp(2*dl)
   shift=ep*(J[2]+ep*(J[1]/2+ep*(J[0]/6+ep*density/24)))
   J[3]+=shift
   J[2]+=ep*(J[1]+ep*(J[0]/2+ep*density/6))
   J[1]+=ep*(J[0]+ep*density/2)
   J[0]+=ep*density
   a*=exp(dl)
   S+=width*np.sqrt(shift*8*pi)*r.normal(size=len(S))
 return pack((prev[7]-prev[:7]).T/sqrt(.315),prev[8:].T/sqrt(.315))
for n,steps,seed,init in [(65536,32,45023,False),(65536,8,45024,False),(32768,128,45025,False),(65536,32,45026,True)]:
 print('stress',n,steps,seed,init,len(evolve(n,steps,seed,1.,init)))
from scipy.optimize import brentq
for steps,startseed,rep,w in [(32,50010,16,1.),(32,50030,4,None)]:
 mu=np.concatenate([evolve(65536,steps,startseed+i,w) for i in range(rep)])
 N=rep*65536
 print('sample',N,w,len(mu),len(mu)/N)
 for p in [P,A]:
  W,M=weight(mu,p);Z=float(weight(base,p)[0][0])
  for n in [N,len(mu)]:
   x=W.sum()/n/M
   def fun(y):return n*(sp.xlogy(x,x/y)+(1-x)*(np.log1p(-x)-np.log1p(-y)))-np.log(20)
   up=brentq(fun,max(1e-50,x),.7,xtol=1e-18)
   print('dim',len(p),'N',n,'ESS %.5g mean BF %.5g upper %.7g'%(W.sum()**2/(W@W),x*M/Z,up*M/Z))
