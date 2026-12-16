from math import comb
def chains(n,D,w,mix=True):
 assert n>=4 and n%2==0
 diag=lambda j:D*(1 if j%2 else 2)
 def links(n):return [w*w*(n-k)*(k+1) for k in range(n)]
 # endpoint shift from 2D to D even without coherence
 central=[D]+[diag(k) for k in range(n+1)]+[D]
 central[1]=central[-2]=D
 if mix: yield 'central',1,central,[D*D]+links(n)+[D*D]
 else:
  yield 'outside',2,[D],[]
  yield 'middle',1,central[1:-1],links(n)
 for r in range(1,n):
  h=[diag(k) for k in reversed(range(r+1))]
  t=[diag(k) for k in range(n-r+1)]
  h[-1]=t[0]=D
  if mix:yield f'pair{r}',comb(n,r),h+t,links(r)+[D*D]+links(n-r)
  else:
   yield f'left{r}',comb(n,r),h,links(r)
   yield f'right{r}',comb(n,r),t,links(n-r)
 # Interior spin chains in subspaces with r singly occupied, d double occupancies.
 for r in range(n+1):
  for d in range(n-r+1):
   for i in range(r//2+1):
    if i==0 and (d==0 or d+r==n):continue
    dim=comb(n,r)*comb(n-r,d)*(comb(r,i)-(comb(r,i-1) if i else 0))
    yield f'other{r},{d},{i}',dim,[diag(k+d+i) for k in range(r-2*i+1)],links(r-2*i)
def matrix(v,g):
 import numpy as np
 a=np.diag(v).astype(float)
 b=np.diag(np.sqrt(g),1)
 return a+b+b.T
