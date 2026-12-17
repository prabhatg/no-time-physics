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
 assert row(base)<20 and 0<k<5*10**10
 I=np.eye(len(base))
 lower=base-np.diag(sign*((k-5)/1e10))
 R=lower-2.5e-10*I
 L=cholesky(R,lower=True)
 bound=row(R-L@L.T)+1e-12*row(abs(L)@abs(L.T))+err+1e-12
 assert bound<2.49e-10,(bound,err)
 upper=base-np.diag(sign*((k+5)/1e10))
 y=eigh(upper,subset_by_index=[0,0])[1][:,0]
 assert .99<y@y<1.01
 result=y@(upper@y)
 assert result+1.02*err+3e-11<0,(result,err)
 return k-6,k+6
for L in (384,512,768):
 p=d/str(L)
 rows=list(csv.reader((p/'256').open()))
 assert len(rows)==(18 if L==384 else 6)
 for r,s in zip(rows,csv.reader((p/'128').open()),strict=True):
  assert r[2:5]==s[2:5] and max(abs(float(a)-float(b)) for a,b in zip(r[5:],s[5:]))<2e-8
  name,g,P=r[2:5];j=int(P)*L//8
  mat=np.fromfile(p/(name+g+'-'+str(j)),dtype='float64').reshape((L,1+2*L,2))
  assert np.isfinite(mat).all() and (mat[:,:,0]<=mat[:,:,1]).all()
  K=mat[:,0,:]
  tl,tu=K.min(axis=0)
  if j==0:assert min(K[1:,0])>2 and K[0,0]<=2<=K[0,1]
  t=round(float(r[5])*10**10)
  assert t-2<tl*1e10<=tu*1e10<t+2
  def load(A):
   assert np.all(A[:,:,0]<=A[:,:,1].T)
   M=A.mean(axis=2);M=(M+M.T)/2
   return M,np.max(np.maximum(abs(A[:,:,0]-M),abs(A[:,:,1]-M)).sum(axis=1))+1e-13
  H,h=load(mat[:,1::2]);V,v=load(mat[:,2::2])
  assert np.min(np.diag(H)-np.sum(abs(V),axis=1)-np.sum(abs(H),axis=1)+abs(np.diag(H)))>1
  e0=eigh(H,subset_by_index=[0,0],eigvals_only=True)[0]
  W=cholesky(H-V,lower=True)
  e1=np.sqrt(eigh(W.T@(H+V)@W,subset_by_index=[0,0],eigvals_only=True)[0])
  print(L,name,g,P,e0-float(r[7]),e1-float(r[8]),h,v,file=sys.stderr)
  assert max(abs(e0-float(r[7])),abs(e1-float(r[8])))<1e-7
  E=check(H,None,h,e0);B=check(H,V,h+v,e1)
  print(L,name,g,P,t-3,t+3,*E,*B,sep=',',flush=True)
