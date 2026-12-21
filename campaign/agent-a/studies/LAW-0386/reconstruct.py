"""Two Poisson colors. Preparation emits order counts. No host exponent goes to read()."""
import numpy as np
from scipy.special import beta
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.stats import t as student,binomtest
from math import pi,comb,sqrt
from numpy.polynomial import Polynomial as P
from concurrent.futures import ProcessPoolExecutor
K=4*pi/3
times=np.array([1/3,4/9,5/9,2/3,.72])
spans=np.array([.32,.4,.8])
pts=np.r_[np.zeros(5),-.16,.16,-.2,.2,-.4,.4]
ages=np.r_[times,np.full(6,.5)]
def prob(d):return np.prod([(d-j)/(2*d-j) for j in range(4)])
def impulse(p):
 coeff=[]
 for j in range(0,4*p+1,2):
  def f(u):
   return 96*comb(4*p,j)*(1+u)**(4*p-j)*min(u,1-u)**(j+3)/((j+1)*(j+3))
  coeff.append(quad(f,0,1,points=[.5])[0])
 return P(coeff)(P([1,-9/sqrt(pi*32000/24)]))
def prepare(gen,p,N):
 d=4*p+4
 # Disjoint independent pairs. Probability of either orientation, conditional on total.
 pairs=gen.poisson(N/2)//2
 rel=gen.binomial(pairs,2*prob(d))
 # Independent probe color. Sample only within a cover of all probes.
 # First the .72 probe. Then add new parts of the two outer .5 probe cones.
 # .32 and .40 probes lie inside the .72 cone. Multi-cover keeps first occurrence.
 Q=np.zeros(14,int)
 n=0
 prev=[]
 union=0.
 for T,X in [(.72,0.),(.5,-.4),(.5,.4)]:
  J=gen.poisson(N/2*T**d)
  for j in range(0,J,50000):
   b=min(50000,J-j)
   t=T*gen.beta(d-3,4,b)
   r=(T-t)*np.cbrt(gen.random(b))
   x=r*gen.uniform(-1,1,b)
   y=r*r-x*x
   x+=X
   keep=np.ones(b,bool)
   for A,B in prev:keep&=(t+np.sqrt(y+(x-B)**2)>=A)
   x,y,t=x[keep],y[keep],t[keep]
   flags=[t+np.sqrt(y+(x-X0)**2)<T0 for T0,X0 in zip(ages,pts)]
   flags.extend([flags[i]&flags[i+1] for i in (5,7,9)])
   Q+=np.array([np.count_nonzero(v) for v in flags])
   n+=len(t)
  prev.append((T,X))
 # Only the marginal distribution of the outside total is needed.
 # Get mean union exactly by axial disk integration for the three cone cover.
 n+=gen.poisson(N/2*(1-volume(d)))
 return pairs,rel,n,Q
from functools import lru_cache
@lru_cache(None)
def volume(d):
 # Central plus two side balls, at most pairwise additions since their mutual
 # overlap lies in central. Divide by full cone volume. Plane cuts spheres at b.
 def excess(t):
  R=.72-t; r=.5-t; l=.4
  if R+r<=l:return r**3
  b=(R*R-r*r+l*l)/(2*l)
  cap=lambda r,h:h*h*(3*r-h)/4
  return cap(r,r+l-b)-cap(R,R-b)
 return .72**d+2*quad(lambda t:t**(d-4)*excess(t),0,.5,points=[.41],epsabs=1e-19)[0]/beta(d-3,4)
def lens(x,d):return (1-x/2)**(d-1)*(1+(d-2)*x/4)
def read(pairs,rel,n,q,r):
 ret=np.full(11,np.nan)
 if not pairs or not n:return ret
 c=rel/(2*pairs)
 if not 0<c<1/16:return ret
 d=brentq(lambda u:prob(u)-c,3.000000001,1e8)
 p=(d-4)/4
 t=(q[:5]/n)**(1/d)
 ret[0]=d
 ds=[]
 for j in range(3):
  z=(q[5+2*j]+q[6+2*j])/(2*n)
  if q[11+j]>0 and q[11+j]<z*n:
   x=brentq(lambda x:lens(x,d)-q[11+j]/(z*n),0,2)
   ds.append(x*z**(1/d))
  else:ds.append(np.nan)
 ret[1:4]=ds
 if ds[0]>0:ret[4]=ds[1]/ds[0]
 if np.any(np.diff(t)<=0) or t[0]<.12 or t[4]>.85:return ret
 a,b,_,h,_=t
 C=(n/(K*r*beta(d-3,4)))**.25
 ret[5]=(b-a)/(h-a)
 ret[6]=C*(h**(p+1)-a**(p+1))/(p+1)
 ret[7]=C*((q[5]+q[6])/(2*n))**(p/d)*ds[0]
 ret[8]=(h/a)**p
 ret[9]=(a*h)**p/sqrt(quad(lambda u:6*u*(1-u)*(a+(h-a)*u)**(4*p),0,1)[0])
 ret[10]=a
 return ret
def run(item):
 p,e,k=item
 N=2**e;d=4+4*p
 pairs,rel,n,q=prepare(np.random.default_rng([386,p,e,k]),p,N)
 res=read(pairs,rel,n,q,N/2/(K*3**(4*p)*beta(d-3,4)))
 rng=np.random.default_rng([386,p,e,k,1])
 x=rng.uniform(0,2,8192)
 quiet=np.count_nonzero(rng.poisson(x*x*impulse(p)(x))==0)
 raw=4*2**p/sqrt(pi)*quiet/8192
 return [p,e,k,pairs,rel,n,*q,quiet,*res,raw,raw/res[9]]
if __name__=='__main__':
 names='D span32 span40 span80 wider gap proper length redshift H age raw corrected'.split()
 with ProcessPoolExecutor(max_workers=4) as pool:
  rows=list(pool.map(run,[(p,e,k) for p in (1,2) for e in (12,16,20,24) for k in range(32)]))
 with open('trials.tsv','w') as f:
  print(*'p e trial pairs related total t0 t1 t2 t3 t4 l32 r32 l40 r40 l80 r80 s32 s40 s80 empty'.split(),*names,sep='\t',file=f)
  for row in rows:print(*row[:21],*['%.8g'%z for z in row[21:]],file=f,sep='\t')
 with open('stats.tsv','w') as f:
  print(*'p e name truth valid mean low95 high95 sd q10 median q90 medianAbsRelAll passes'.split(),file=f,sep='\t')
  for p in (1,2):
   d=4+4*p
   H=2**p/sqrt(impulse(p)(0))
   truth=[d,.32,.40,.80,1.25,1/3,(2**(p+1)-1)/(3*(p+1)),.32*1.5**p,2**p,H,1/3,H,1.]
   for e in (12,16,20,24):
    Z=np.array([t for t in rows if t[:2]==[p,e]])
    print('host,exponent',p,e,'empty lens',*(Z[:,17:20]==0).sum(0))
    for j,(label,tar) in enumerate(zip(names,truth)):
     y=Z[:,21+j]
     v=y[np.isfinite(y)];n=len(v)
     err=abs(y/tar-1)
     passn=int(np.sum(err<(.03 if label=='corrected' else .05)))
     m=v.mean() if n else np.nan
     sd=v.std(ddof=1) if n>1 else np.nan
     delta=sd*student.ppf(.975,n-1)/sqrt(n) if n>1 else np.nan
     q=np.quantile(v,[.1,.5,.9]) if n else [np.nan]*3
     with np.errstate(invalid='ignore'):loss=np.median(np.where(np.isfinite(err),err,np.inf))
     print(p,e,label,'%.8g'%tar,n,*['%.7g'%x for x in [m,m-delta,m+delta,sd,*q,loss]],passn,file=f,sep='\t')
     if label=='corrected':
      ci=binomtest(passn,32).proportion_ci()
      print(n,'usable %.7g [%.7g %.7g]'%(m,m-delta,m+delta),'individual',passn,'[%.4g %.4g]'%ci)
