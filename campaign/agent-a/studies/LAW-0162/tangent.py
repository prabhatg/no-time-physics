from geometry import *
from itertools import combinations
H=[150133,-43394,12368,-33412,36910,51424,24608,13784,-16066,2426,-61374,-17390]
chars=list(product(range(3),repeat=2))
def negative(a):return tuple(-i%3 for i in a)
def eig(a,b,ch,p,z):
 for m in M(a,b):
  t=orbit(m)
  if m!=t[0] or deg(m)[1]!=ch[0] or len(t)==1 and ch[1]:continue
  yield {rot(m,i):pow(z,i*ch[1]%3,p) for i in range(len(t))}
def times(r,s,p):
 u={}
 for m,c in r.items():
  for k,d in s.items():u[mul(m,k)]=(u.get(mul(m,k),0)+c*d)%p
 assert all(u.get(m,0)==u.get(rot(m),0) and deg(m)[1]==0 for m in u)
 return {i:u[m] for i,m in enumerate(sym()) if u.get(m,0)}
def spaces(a,b,p,z):
 return {c:[times(t,u,p) for t in eig(a,b,c,p,z) for u in eig(3-a,3-b,negative(c),p,z)] for c in chars}
def dot(a):return sum(H[i]*j for i,j in a.items())
def test(p):
 z=next(i for i in range(2,p) if pow(i,3,p)==1)
 D=spaces(1,1,p,z); T=spaces(3,0,p,z)
 print('prime',p,'root',z)
 for c in chars:
  print('bilinear',c,'h response',[dot(a)%p for a in D[c]])
  assert len(D[c])==4 and any(dot(a)%p for a in D[c])
 from collections import Counter
 for k in range(1,5):
  rs=Counter()
  for group in combinations(chars,k):
   u=sum([D[c] for c in group],[])
   r=len(frame(u,p)); s=len(frame(u+[dict(enumerate(w))],p))
   rs[r,s]+=1
  print('B',k,sorted(rs.items()))
 for k in (1,4):
  R=Counter()
  for group in combinations(chars,k):
   u=sum([D[c] for c in group],[])
   for a,b in combinations(chars,2):
    t=u+T[a]+T[b]
    r=len(frame(t,p));s=len(frame(t+[dict(enumerate(w))],p))
    R[r,s]+=1
  print('B+2',k,sorted(R.items()))
if __name__=='__main__':
 for p in (10009,10039):test(p)
