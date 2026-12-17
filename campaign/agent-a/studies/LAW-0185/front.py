from common import *
from itertools import combinations
import csv
def check():
 for d in [2,4]:
  for R in [sample(d,40,3)[1],grid(d,3)[1]]:
   E,Q,n=diamonds(R)
   edges={tuple(e):i for i,e in enumerate(E)}
   actual=set()
   for x,y in zip(*np.where(R)):
    mid=np.flatnonzero(R[x]&R[:,y])
    assert ((x,y) in edges)==(not len(mid))
    paths=[(edges[x,k],edges[k,y]) for k in mid if (x,k) in edges and (k,y) in edges]
    actual.update((*a,*b,len(mid)) for a,b in combinations(paths,2))
   assert len(Q)==len(actual) and actual==set(map(tuple,np.column_stack([Q,n])))
def trial(P,R,mark):
 N=len(R); C=intervals(R); L=R&(C==0)
 B=csr_matrix(L,dtype=np.int32); A=(B@B).tocoo()
 sel=A.data>=2;i=A.row[sel];j=A.col[sel];n=C[i,j]
 count=A.data[sel].astype('int64');q=count*(count-1)//2
 res=[N,L.sum(),q[n==2].sum(),q.sum(),round(q@(.75**(n-2)),5)]
 if not mark:return res+['']*4
 # Old apexes and interiors unchanged. New link row belongs to lower tip.
 s=~R.any(axis=0)
 S=np.zeros((N,4),bool)
 src=s.astype(np.int32)@B
 S[:,2]=(src>=2)&(R.sum(0)==2)
 S[:,3]=src>=2
 S[:,0]=True
 S[:,1]=L.sum(0)>=2
 # For scalar multiplicity a single parent with multiple paths also suffices.
 D=A.tocsr().T.tocsr()
 parents=B.T.tocsr()
 for y in range(N):
  if not s[y] and not S[y,1]:S[y,1]=S[parents.indices[parents.indptr[y]],1]
  sl=slice(D.indptr[y],D.indptr[y+1])
  z=D.indices[sl][D.data[sl]>=2]
  if len(z):
   S[y,2]|=S[z[C[z,y]==2],2].any()
   S[y,3]|=S[z,3].any()
 assert (S[:,2]<=S[:,3]).all() and (S[:,3]<=S[:,1]).all()
 mask=(P[:,0]>=.65)&(P[:,0]<=1)
 v=np.linalg.norm(P[mask,1:],axis=1)/P[mask,0]
 return res+list(np.round((S[mask]*v[:,None]).max(axis=0,initial=0),10))
check()
with open('front.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('d kind n rep actual links small all weight scalar coherence smallRelay allRelay'.split())
 for d in [2,4]:
  for kind in ['fixed','grid','poisson']:
   for n in ([128,512,2048] if kind=='poisson' else [81,256,625]):
    data=[]
    for k in range(dict(fixed=12,grid=1,poisson=24)[kind]):
     P,R=grid(d,round(n**(1/d))) if kind=='grid' else sample(d,n,k,kind)
     if kind!='grid' and k==0:
      V=P.copy();V[:,0]=P[:,0]*2.125-P[:,1]*1.875;V[:,1]=P[:,1]*2.125-P[:,0]*1.875
      assert np.array_equal(relation(V),R)
     a=trial(P,R,kind=='poisson');w.writerow([d,kind,n,k,*a]);data.append(a[:9 if kind=='poisson' else 5])
    X=np.array(data);Y=X[:,1:5]/X[:,0,None]
    print(d,kind,n,'cost/N',Y.mean(0).round(4),'sd',Y.std(0).round(4))
    if kind=='poisson':
     v=X[:,5:];r=v.mean(0)/v[:,0].mean()
     print('  front',v.mean(0).round(5),'ratio',r.round(5),'se',((v-v[:,:1]*r).std(0,ddof=1)/np.sqrt(24)/v[:,0].mean()).round(5),'misses',(v==0).sum(0))
