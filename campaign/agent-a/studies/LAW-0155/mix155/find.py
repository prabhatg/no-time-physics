from verify import *
import numpy as np
D=np.array([M.col_join(B[0]).tolist() for M,B in [mats({i:1 for i in {r,dual(r)}}) for r in mons]],dtype=np.int64)
def red(G,p):
 G=np.array(G)%p;n,m=G.shape
 l=0;R=np.eye(n,dtype=np.int64);A=[]
 for j in range(m):
  if l==n:break
  i=next((i for i in range(l,n) if G[i,j]),None)
  if i is None:continue
  G[[l,i]]=G[[i,l]];R[[l,i]]=R[[i,l]]
  c=pow(int(G[l,j]),-1,p)
  G[l]=G[l]*c%p;R[l]=R[l]*c%p
  d=G[:,j].copy();d[l]=0
  G=(G-d[:,None]*G[l])%p;R=(R-d[:,None]*R[l])%p;A.append(j);l+=1
 N=np.eye(m,dtype=np.int64)[:,[j for j in range(m) if j not in A]]
 N[A]=-G[:l]@N%p
 return R[l:],N,A
def nojump(P,p):
 for v in ((-2,-3,2,3),(-2,-4,2,4),(-2,-4,3,3)):
  A=line(tuple(i-2 for i in v));B=line(v)
  G=np.array([[P.get(tuple((b-a if i>=0 else a-b) for i,a,b in zip(v,x,y)),0) for x in A] for y in B],dtype=np.int64)
  if len(red(G,p)[2])!=len(B):return False
 return True
def lookup(v,p):
 P={i:int(w) for r,w in zip(mons,v) for i in {r,dual(r)}}
 G=np.array(v)@D.reshape((21,-1));G=G.reshape((14,15))
 U,N,A=red(G,p)
 assert len(A)==12 and len(red(G[:12],p)[2])==12
 J=(U@D@N).reshape((21,6))
 r=len(red(J,p)[2])
 if r<6:return ('jac',r)
 if not nojump(P,p):return 'jump'
 try:check(P,p)
 except AssertionError as e:return 'geo' if str(e) else 'free'
 print('FOUND',v,'Jacob',red(J.T,p)[2],'pivots',A);return 'YES'
if __name__=='__main__':
 from collections import Counter
 c=Counter()
 for l in open('candidates'):
  i,*v=map(int,l.split())
  out=lookup(v,7);c[out]+=1
  if out=='YES':break
 print(c)
