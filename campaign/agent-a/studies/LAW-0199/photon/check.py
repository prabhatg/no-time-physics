"""Verify poles by Cholesky residual and a negative direction on an affine pencil."""
import numpy as np
from scipy.linalg import cholesky, eigh
import csv,sys
from pathlib import Path
d=Path(sys.argv[1])
def row(A):return np.max(np.sum(abs(A),axis=1))
def check(H,V,err,E):
 n=len(H);k=round(float(E)*10**10)
 if V is None:
  base=H;sign=np.ones(n)
 else:
  base=np.block([[H,V],[V,H]])
  sign=np.r_[np.ones(n),-np.ones(n)]
 # Common approximation to both endpoints. Include tick and pencil rounding.
 assert row(base)<24 and 0<k<5*10**10
 I=np.eye(len(base))
 lower=base-np.diag(sign*((k-50)/1e10))
 R=lower-2.5e-9*I
 L=cholesky(R,lower=True)
 bound=row(R-L@L.T)+1e-12*row(abs(L)@abs(L.T))+err+1e-12
 assert bound<2.49e-9,(bound,err)
 upper=base-np.diag(sign*((k+50)/1e10))
 y=eigh(upper,subset_by_index=[0,0])[1][:,0]
 assert .99<y@y<1.01
 result=y@(upper@y)
 assert result+1.02*err+3e-11<0,(result,err)
 return k-51,k+51
for case in sys.argv[2:]:
 p=d/case
 L,W,b=map(int,case.split('-'))
 rows=list(csv.reader((p/'256').open()))
 assert len(rows)==(16 if b>=100 else 2)
 for r in rows:
  name,g,P,style,lam=r[3:8];j=int(P)*L//W
  assert abs(float(lam)*1000-round(float(lam)*1000))<1e-8
  n=L if b==201 or b<100 else sum(min(i,L-i)<=120 and min((j-i)%L,(i-j)%L)<=120 for i in range(L))
  assert r[:3]==list(map(str,(L,W,b)))
  mat=np.fromfile(p/(name+g+'-'+P+style+lam),dtype='float64').reshape((n,1+2*n,2))
  assert np.isfinite(mat).all() and (mat[:,:,0]<=mat[:,:,1]).all()
  K=mat[:,0,:]
  tl,tu=K.min(axis=0)
  if j==0:assert min(K[1:,0])>2 and K[0,0]<=2<=K[0,1]
  t=round(float(r[8])*10**10)
  assert t-10<tl*1e10<=tu*1e10<t+10
  def load(A):
   assert np.all(A[:,:,0]<=A[:,:,1].T)
   M=A.mean(axis=2);M=(M+M.T)/2
   return M,np.max(np.maximum(abs(A[:,:,0]-M),abs(A[:,:,1]-M)).sum(axis=1))+1e-13
  H,h=load(mat[:,1::2]);V,v=load(mat[:,2::2])
  assert np.min(np.diag(H)-np.sum(abs(V),axis=1)-np.sum(abs(H),axis=1)+abs(np.diag(H)))>1
  e0=0.
  RL=cholesky(H-V,lower=True)
  e1=np.sqrt(eigh(RL.T@(H+V)@RL,subset_by_index=[0,0],eigvals_only=True)[0])
  print(case,name,g,P,style,lam,e0-float(r[9]),e1-float(r[10]),h,v,file=sys.stderr)
  assert max(abs(e0-float(r[9])),abs(e1-float(r[10])))<1e-7
  E=(0,0);B=check(H,V,h+v,e1)
  assert row(V)+v<.099 and B[1]<t-1000
  if style=='ret':
   # H(E*) + perturbation stays above 1 on [0,T].
   assert np.min(2*np.diag(H)-np.sum(abs(H),axis=1))-h>[.03,.11,.30,.45][int(P)]*tu+1.001
   # Check a positive and negative margin AT trial energy.
   k=round(float(r[10])*1e10)
   assert abs(k-float(r[10])*1e10)<.4999999
   # Frozen pole within 53 ticks. Double for implicit response.
   assert max(abs(k-x) for x in B)<=55
   B=k-120,k+120
  print(*r[:8],t-11,t+11,*B,sep=",",flush=True)
