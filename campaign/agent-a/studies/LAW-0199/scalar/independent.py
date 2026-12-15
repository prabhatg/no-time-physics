"""Real-space signed seam and full Hilbert space projection. Numerical cross-check only."""
import numpy as np
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import eigsh
from itertools import combinations,product
from collections import defaultdict
from math import cos,pi
S=set(range(8));odd=set(range(1,8,2))
def vector(v):return frozenset(v)
def kink(x):return len(x^set((i+1)%8 for i in x))
def sector(model,Q,s):
 spin=model=='spin'
 B=8 if spin else 4
 def sets(q):
  if spin:return [vector(c) for c in combinations(S,q)]
  if model=='bare':return [vector(odd.union(c)) for c in combinations(S-odd,q)]
  return [vector(c) for c in combinations(S,4+q)]
 spins=[vector(c) for n in range(9) for c in combinations(S,n)] if spin else [vector([])]
 states=list(product(sets(int(Q>=1)),sets(int(Q>=2)),spins))
 ids={x:i for i,x in enumerate(states)}
 n=len(states)
 a,b,c=[],[],[]
 d,t,u={'spin':(0,.625,0),'sea':(1.11570472,.03979997,.41633638),'bare':(1.41421356,.20710678,.37527293)}[model]
 D=[];T=[];F=[]
 for r,(x,y,z) in enumerate(states):
  def add(q,w):a.append(r);b.append(ids[q]);c.append(w)
  if spin:
   D.append((2*kink(z)-8)/8+2*len(x&z)+2*len(y&z)-Q)
   for j in range(8):
    if j not in z:add((x,y,z|{j}),-1)
   hop=[(1,t)]
  else:
   D.append(d*(len(x^odd)+len(y^odd))-u*len((x^odd)&(y^odd)))
   hop=[(2,t)]+([(1,.625)] if model=='sea' else [])
  for j,w in hop:
   for i,q in enumerate((x,y)):
    for l in q:
     p=(l+j)%8
     if p not in q:
      arr=[x,y,z];arr[i]=(q-{l})|{p}
      add(tuple(arr),w if s and p<l else -w)
  T.append(ids[tuple(vector((l+8//B)%8 for l in q) for q in (x,y,z))])
  F.append((-1)**(s*sum(l+8//B>=8 for q in (x,y) for l in q)))
 H=coo_matrix((c,(a,b)),shape=(n,n)).tocsr()
 H=H+H.T+diags(D)
 T=coo_matrix((F,(T,range(n))),shape=(n,n)).tocsr()
 assert np.max(abs((T@H-H@T).data),initial=0)<1e-10
 return H,T,B
cases=defaultdict(list)
for line in open('poles.log'):
 model,Q,s,k,n,v=line.split();cases[model,int(Q),int(s)].append((int(k),int(v)/1e8))
for key,targets in cases.items():
 H,T,B=sector(*key);n=H.shape[0]
 for k,v in targets:
  phase=(2*k+key[1]*key[2])% (2*B)
  V=eye(n,format='csr');P=0
  for j in range(B):
   P=P+V*(cos(pi*j*phase/B)*(1 if phase%B==0 else 2)/B)
   V=T@V
  assert np.max(abs((P@P-P).data),initial=0)<1e-11
  D=H-P*80
  e=eigsh(D,which='SA',k=1,v0=np.random.default_rng(199).normal(size=n),tol=1e-12,return_eigenvectors=False)[0]+80 if n>1 else H[0,0]
  assert abs(e-v)<1e-8,(key,k,v,e)
print('Real-space seam projection agrees with every orbit reading to 1e-8',sum(map(len,cases.values())))
