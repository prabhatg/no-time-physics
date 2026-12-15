"""Adapted geometry, Wilson sweep and single-flavor H from ../prior/cell.py."""
import numpy as np
from itertools import product
from scipy.sparse import csr_matrix
from scipy.linalg import cho_factor,cho_solve
import sys
from readout import measure
np.set_printoptions(precision=6,suppress=True)
def run(L,T,start,out):
 shape=np.array([L,L,L,T]);dims=tuple(2*shape)
 N=int(np.prod(shape));V=16*N
 pos=np.indices(dims).reshape(4,-1)
 at=lambda p:np.ravel_multi_index(tuple(p),dims,mode='wrap')
 def step(j):return np.eye(4,dtype=int)[:,j,None]
 plus=np.array([at(pos+step(j)) for j in range(4)])
 minus=np.array([at(pos-step(j)) for j in range(4)])
 masks=pos.sum(0)%2
 rng=np.random.default_rng([186,L,T,max(0,start)])
 U=np.ones((4,V),complex)
 def sweep():
  for j in range(4):
   for par in [0,1]:
    x=np.where(masks==par)[0];y=plus[j,x];B=0
    for i in range(4):
     if i==j:continue
     a=minus[i,x];b=minus[i,y]
     B+=U[i,x]*U[j,plus[i,x]]*U[i,y].conj()+U[i,a].conj()*U[j,a]*U[i,b]
    U[j,x]=np.exp(1j*rng.vonmises(np.angle(B),2*abs(B)))
 def loops():
  f=[]
  for j in range(4):
   for k in range(j):
    f.append(U[j]*U[k,plus[j]]*(U[k]*U[j,plus[k]]).conj())
  return np.array(f)
 sites=np.arange(N);coarse=np.indices(tuple(shape)).reshape(4,-1)
 X=at(2*coarse)
 # sum corner->center transports recursively (links point back to their tail)
 pieces=[]
 for z in sorted(product([0,-1,1],repeat=4),key=lambda z:sum(map(abs,z))):
  k=sum(map(abs,z))
  if not k:continue
  p=2*coarse+np.array(z)[:,None];q=at(p)
  terms=[]
  for j,v in enumerate(z):
   if v:
    prev=list(z);prev[j]=0
    terms.append((tuple(prev),j,at(p-step(j)) if v>0 else q,v>0))
  pieces.append((z,k,q,terms,np.sqrt((2**k)/81)/2**k))
 ri=np.concatenate([z[2] for z in pieces]);ci=np.tile(sites,len(pieces))
 def mat():
  table={(0,)*4:np.ones(N,complex)};vals=[]
  for z,k,q,terms,w in pieces:
   table[z]=sum(table[prev]*(U[j,x].conj() if conj else U[j,x]) for prev,j,x,conj in terms)/k
   vals.append(w*table[z])
  A=csr_matrix((np.concatenate(vals),(ri,ci)),shape=(V,N))
  return 1.51*np.eye(N)-1.5*((A.conj().T@A).toarray()+np.eye(N)/81)
 H=mat()
 spectrum=.01+1.5*(1-np.prod((2+np.cos(2*np.pi*coarse/shape[:,None]))/3,axis=0))
 assert max(abs(np.linalg.eigvalsh(H)-np.sort(spectrum)))<1e-10
 if start==1:U[:]=np.exp(2j*np.pi*rng.random(U.shape))
 if start>=0:
  for it in range(60):sweep()
 for r in range(32 if start>=0 else 1):
  if start>=0:
   for it in range(3):sweep()
  H=mat()
  ch=cho_factor(H);ld=2*np.log(ch[0].diagonal().real).sum()
  G=cho_solve(ch,np.eye(N))
  z=measure(shape,coarse,X,U,plus,G)
  if r==0:
   # Consume the same variates as the 186 seed stream.
   old=U.copy();g=np.exp(1j*rng.normal(size=V));U[:]=g*U*g[plus].conj()
   R=mat()
   assert np.max(abs(R-g[X,None]*H*g[None,X].conj()))<1e-10
   assert np.max(abs(measure(shape,coarse,X,U,plus,np.linalg.inv(R))-z))<1e-10
   U[:]=old
  print(L,T,start,r,*[format(a,'.13g') for a in (ld,loops().real.mean(),*z)],file=out,flush=True)
if __name__=='__main__':
 for T in (4,8,12):
  for L in (2,3):
   for start in (-1,0,1):run(L,T,start,sys.stdout)
