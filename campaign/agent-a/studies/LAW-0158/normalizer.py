"""Test the full ambient holomorphic normalizer modulo deck on the actual P."""
from geometry import w
from bench import *
from flint import nmod_mat as mat
import csv
def run(q,writer):
 z=next(i for i in range(2,q) if pow(i,3,q)==1)
 def matrix(f):return mat([[int(f(i,j))%q for j in x] for i in x],q)
 I=matrix(lambda i,j:i==j)
 S=matrix(lambda i,j:(i+1)%3==j)
 D=matrix(lambda i,j:(i==j)*z**i)
 F=matrix(lambda i,j:z**(i*j))
 G=matrix(lambda i,j:(i==j)*z**(i*i))
 def key(A):
  a=list(map(int,A.entries()))
  c=pow(next(t for t in a if t),-1,q)
  return tuple(t*c%q for t in a)
 def group(gens):
  table={key(I):I}
  queue=[I]
  for A in queue:
   for g in gens:
    B=A*g
    if key(B) not in table:
     table[key(B)]=B
     queue.append(B)
  return table
 W=group([S,D]);C=group([F,G,S,D])
 assert len(C)==216 and len(W)==9
 for A in C.values():
  assert all(key(A*T*A.inv()) in W for T in [S,D])
 # Right deck cosets. The y action is the contragredient up to an independent Weyl shift.
 reps={}
 for A in C.values():
  reps.setdefault(min(key(A*T) for T in W.values()),A)
 assert len(reps)==24
 basis=M(3,0)
 def cube(A):
  cols=[]
  for m in basis:
   p={():1}
   for i in m:
    r={}
    for l,t in p.items():
     for j in x:add(r,{mul(l,(j,)):int(A[i,j])},t,q)
    p=r
   cols.append([p.get(l,0) for l in basis])
  return mat(cols,q)
 P=shape(w)
 B=mat([[P.get(m+tuple(3+i for i in l),0)%q for l in basis] for m in basis],q)
 hit=[]
 for i,A in enumerate(reps.values()):
  for j,T in enumerate(W.values()):
   Y=T*A.inv().transpose()
   for swap in range(2):
    U=cube(A).transpose()*B*cube(Y)
    if swap:U=U.transpose()
    d=U*B[0,0]-B*U[0,0]
    witness=next(((k,int(t)) for k,t in enumerate(d.entries()) if t),None)
    if not witness:hit.append((i,j,swap))
    writer.writerow([q,i,j,swap,*(witness or (-1,0))])
 print(q,'Weyl',len(W),'Clifford',len(C),'quotient candidates',432,'stabilizers',hit)
 assert hit==[(0,0,0)]
with open('symmetry.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow('prime coset shift swap coefficient residual'.split())
 for q in (10009,10039):run(q,wr)
