"""Unit volume flat diamonds. Source pinned to lower tip. Off diagonal kernels only."""
from math import pi,sqrt
import numpy as np
from scipy.sparse import csr_matrix
from scipy.linalg import solve_triangular
def diamond(rho,d,rng):
 n=rng.poisson(rho)
 if d==2:
  x=rng.random((n,2))
  x=x[np.argsort(x.sum(1))]
  C=(x[:,None]>x).all(2)
 else:
  T=(24/pi)**.25
  h=T/2*rng.random(n)**.25
  t=np.where(rng.random(n)<.5,h,T-h)
  inds=np.argsort(t); t=t[inds]
  y=rng.normal(size=(n,3))
  y*=((h*rng.random(n)**(1/3))/np.linalg.norm(y,axis=1))[:,None]
  y=y[inds]
  dt=t[:,None]-t
  D=np.sum(y*y,axis=1)
  C=(dt>0)&(D[:,None]+D-2*y@y.T<dt**2)
 B=np.zeros((n+1,n+1),bool)
 B[1:,0]=True;B[1:,1:]=C
 return B
def W(n,e):
 if e==1:return np.array([1.,-9.,16.,-8.,0.])[np.minimum(n,4)]
 z=e/(1-e)
 return (1-e)**n*(1-9*n*z+8*n*(n-1)*z*z-(4/3)*n*(n-1)*(n-2)*z**3)
def interval(C):
 L=csr_matrix(C,dtype=np.int64)
 i,j=L.nonzero()
 return i,j,(L@L).toarray()[i,j]
def kernels(C,rho,d):
 n=len(C)
 def solve(A):
  return solve_triangular(-A,A[:,0],lower=True,unit_diagonal=True,check_finite=False)
 if d==2:
  return {'C2':C[:,0]*.5,'M2':-rho*solve(-.5/rho*C)}
 i,j,m=interval(C)
 L=np.zeros((n,n))
 L[i,j]=m==0
 out={'link':sqrt(rho/6)/(2*pi)*L[:,0]}
 for tag,r in [('sharp',rho),('fraction',rho/8),('smeared',8.)]:
  e=r/rho
  A=np.zeros_like(L)
  A[i,j]=e*W(m,e)
  c=4/sqrt(6)*sqrt(r)
  out[tag]=rho/c*solve(A)
  if tag=='smeared':out['BDkernel']=rho*c*A[:,0]
 # Smooth fixed alternative with W0, a negative chain coefficient and physical density 8
 A=np.zeros_like(L)
 A[i,j]=-8/rho*(1-8/rho)**m
 out['alt']=-rho/sqrt(8)*solve(A)
 return out
def main():
 rng=np.random.default_rng(3802)
 print('dim expected q rule mean sampleVar RMSpoint fourSE_flag')
 with open('trials.tsv','w') as f:
  print('d N q trial n retained rule signedSum pointMSE'.replace(' ','\t'),file=f)
  for d in [2,4]:
   for rho in (96,256,640):
    for p in [.25,.5,.75]:
     rows={}
     for t in range(64):
      C=diamond(rho,d,rng)
      K=np.r_[True,rng.random(len(C)-1)<p]
      F=kernels(C,rho,d)
      A=kernels(C[K][:,K],rho*p,d)
      for tag in F:
       delta=(A[tag]-F[tag][K])[1:]
       x,y=delta.sum()/(p*rho),delta@delta/(p*rho)
       rows.setdefault(tag,[]).append((x,y))
       print(d,rho,p,t,len(C)-1,int(K.sum()-1),tag,'%.7g'%x,'%.7g'%y,sep='\t',file=f)
     for tag,row in rows.items():
      x,y=np.array(row).T
      var=x.var(ddof=1)
      if tag=='C2':assert max(abs(x))==0
      print(d,rho,p,tag,*['%.6g'%z for z in [x.mean(),var,sqrt(y.mean())]],int(abs(x.mean())>max(1e-10,4*sqrt(var/64))))
if __name__=='__main__':main()
