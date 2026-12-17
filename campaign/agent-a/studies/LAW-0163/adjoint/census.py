from functools import lru_cache
from itertools import product,combinations
from ast import literal_eval
import sympy as s
from flint import nmod_mat
P={tuple(map(int,k)):t for k,t in literal_eval(open('corners.txt').read().split('nonzero ')[1])}
A=(-1,-1,1,1);B=(-1,1,-1,1)
deg=[A,A,B,B,A,(0,)*4,(0,)*4,(0,)*4]
def sumv(a,b):return tuple(x+y for x,y in zip(a,b))
def basis(w):
 h=sum(t<0 for t in w)
 vec=list(product(*(range(t+1,-0) if t<0 else range(t+1) for t in w)))
 return h,vec
@lru_cache(None)
def line(w,ph):
 dom,I=basis(tuple(t-2 for t in w))
 cod,J=basis(w)
 h=[[0,0] for _ in range(4)]
 for r in (0,1):
  U=[a for a in I if sum(a)%2==ph and a[0]%2==r]
  V=[a for a in J if sum(a)%2==ph and a[0]%2==r]
  M=s.Matrix(len(V),len(U),lambda i,j:P.get(sumv(V[i],tuple(-v for v in U[j])),0))
  rk=M.rank()
  if M.rows*M.cols:
   for p in (10009,10039):
    assert nmod_mat([list(map(int,row)) for row in M.tolist()],p).rank()==rk
  if len(U)>rk:h[dom-1][r]+=len(U)-rk
  if len(V)>rk:h[cod][r]+=len(V)-rk
 return h
def wt(sign):return tuple(sum(a*b for a,b in zip(sign,q)) for q in zip(*deg))
if __name__=="__main__":
 for mask in ['12','34','13','15','135','125','345','1234','5']:
  print(mask)
  for signs in product([-1,1],repeat=len(mask)):
   sign=[0]*8
   for i,sg in zip(mask,signs):sign[int(i)-1]=sg
   ph=sum(sign[:4])//2%2
   w=wt(sign)
   h=line(w,ph)
   if any(sum(row) for row in h):print(''.join('+' if j==1 else '-' for j in signs),w,h)
