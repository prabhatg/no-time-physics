import numpy as np
from scipy.linalg import eigh,cholesky
from pathlib import Path
import sys
d=Path(sys.argv[1])
bounds={r[0]:int(r[3]) for r in map(str.split,open('fine.log' if 'fine' in sys.argv else 'width.log' if len(sys.argv)>2 else 'bath.log')) if r[1]=='radiationDerivative'}
def row(K):return np.max(abs(K).sum(axis=1))
for label in ([576,768] if 'fine' in sys.argv else ['192w2','192w1'] if len(sys.argv)>2 else [8,64,192,288,384]):
 L=int(str(label).split("w")[0])
 rows=[list(map(int,r.split())) for r in open(d/f'c{label}')]
 W=L//48 if L>=576 else 12 if L==288 else 8
 assert [(g,p,h) for g,p,h,*_ in rows]==[(g,p,h) for g in ([4] if label!=L else [1,2] if L in [192,384,576,768] else [2] if L==288 else [1]) for p in range(4) for h in ([1] if L>=576 else range(2))]
 for g,p,h,t,e in rows:
  k=f'{label}-{g}{p}{h}'
  eta=bounds[k]/1e5
  z=np.fromfile(d/k,dtype='float64').reshape(L,3*(L+1),2)
  assert np.all(np.isfinite(z)) and np.all(z[:,:,1]>=z[:,:,0])
  a=z[:,1:-2].reshape(L,L,3,2)
  i=np.arange(L)
  diag=z[:,0]+z[(L*p//W-i)%L,0]
  lo,hi=diag.min(axis=0)
  assert t-50<lo*1e10<hi*1e10<t+50
  V,P,N=[a[:,:,j].copy() for j in range(3)]
  P[i,i]+=z[:,-2];N[i,i]+=z[:,-1]
  def matrix(X):
   assert np.all(X[:,:,0]<=X[:,:,1].T+1e-13)
   Y=X.mean(axis=2);Y=(Y+Y.T)/2
   return Y,row(np.max(abs(X-Y[:,:,None]),axis=2))+1e-12
  V,v=matrix(V);P,b=matrix(P);N,c=matrix(N)
  err=max(b,c)+v
  T=t/1e10;E=e/1e10
  floor=lambda H:np.min(2*np.diag(H)-abs(H).sum(axis=1))
  assert min(floor(P),floor(N))-eta*(T+1e-6)>1.001 and row(V)+v<.099*(min(floor(P),floor(N))-eta*(T+1e-6)) and eta<=.7
  # H(E)+ bath powers have a uniform derivative bound. Enclose K(E*) in operator norm.
  I=np.eye(2*L)
  K=np.block([[P,V],[V,N]])+np.diag(np.r_[-np.ones(L),np.ones(L)])*E
  assert row(K)<25 and err<9e-10
  R=K+2e-9*I;C=cholesky(R,lower=True)
  assert row(R-C@C.T)+1e-12*row(abs(C)@abs(C.T))+err+1e-12<1.99e-9
  u=eigh(K,subset_by_index=[0,0])[1][:,0]
  assert .99<u@u<1.01 and u[:L]@u[:L]>.9
  assert u@(K@u)+1.02*err+1e-10<2e-9
  assert t-e>500
  print(label,W,g,p,h,t-51,t+51,e-100,e+100,bounds[k],sep=',',flush=True)
