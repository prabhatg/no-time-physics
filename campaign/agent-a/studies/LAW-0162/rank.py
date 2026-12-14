"""Exact relation tangent over Q[Z]/(Z²+Z+1)."""
from tangent import *
from collections import Counter
from fractions import Fraction as F
class E(tuple):
 def __new__(cls,x=0,y=0):
  if isinstance(x,E):return x
  return tuple.__new__(cls,(F(x),F(y)))
 def __bool__(s):return any(s)
 def __add__(s,t):
  a,b=E(t);return E(s[0]+a,s[1]+b)
 __radd__=__add__
 def __neg__(s):return E(-s[0],-s[1])
 def __sub__(s,t):return s+-E(t)
 def __mul__(s,t):
  a,b=s;c,d=E(t);return E(a*c-b*d,b*c+a*d-b*d)
 __rmul__=__mul__
 def inv(s):
  a,b=s;n=a*a+b*b-a*b;return E((a-b)/n,-b/n)
 def __pow__(s,i,p=None):return [E(1),s,s*s][i]
 def __mod__(s,p):return s
Z=E(0,1)
def times0(r,s):
 u={}
 for m,c in r.items():
  for k,d in s.items():u[mul(m,k)]=u.get(mul(m,k),E())+c*d
 return {i:u[m] for i,m in enumerate(sym()) if u.get(m)}
def get(a,b):
 return {c:[times0(t,u) for t in eig(a,b,c,None,Z) for u in eig(3-a,3-b,negative(c),None,Z)] for c in chars}
def rem(D,q):
 q=q.copy()
 for i,g in D.items():
  if i not in q:continue
  f=q[i]
  for j,v in g.items():
   s=q.get(j,E())-f*v
   if s:q[j]=s
   else:q.pop(j,None)
 return q
def augment(A,cols):
 B=A.copy()
 for col in cols:
  q=rem(B,col)
  if q:
   i=max(q);f=q[i].inv()
   B[i]={j:f*t for j,t in q.items()}
 return B
D=get(1,1);T=get(3,0)
W=dict(enumerate(map(E,w)))
U=T[(0,0)]
def classify(B,k):
 r=len(B)
 if r==12:return 'full'
 if not rem(B,W):return 'danger base '+str(r)
 if k==2 or rem(augment(B,U),W):return 'unreachable'
 if r==11:return 'Euler'
 if r!=10:return 'danger codim '+str(12-r)
 A=augment(B,[W])
 a,b,c,d=[next(iter(rem(A,v).values()),E()) for v in U]
 return 'nonsingular' if a*d-b*c else 'danger singular'
def score(label,groups):
 counts=Counter()
 for G in groups:
  base=augment({},G)
  for k in range(3):
   for J in combinations(chars[1:],k):
    B=augment(base,[T[j][0] for j in J])
    counts[k,classify(B,k)]+=1
 print(label,sorted(counts.items()))
 return counts
def special(swap,t):
 cols=[]
 for i in range(3):
  b=0 if swap else 3
  q=[(rot((b,b),i),E(1)),(rot((b+1,b+2),i),t)] if t else [(rot((b+1,b+2),i),E(1))]
  for m in M(*((1,3) if swap else (3,1))):
   v={}
   for n,c in q:
    r=mul(m,n)
    if deg(r)[1]:continue
    j=sym().index(orbit(r)[0])
    v[j]=v.get(j,E())+c*(3//len(orbit(r)))
   if v:cols.append(v)
 return cols
if __name__=='__main__':
 print('D & T', [len(augment({},j)) for j in D.values()],[len(augment({},j)) for j in T.values()])
 print('Higgs support',[sum(bool(sum(H[i]*c for i,c in q.items())) for q in j) for j in D.values()])
 scores=[score('four',[sum((D[j] for j in J),[]) for J in combinations(chars,4)]),score('zero',D.values())]
 for swap in [0,1]:
  for j,t in enumerate([None,-E(1),-Z,-Z**2]):
   S=special(swap,t)
   scores.append(score(('exceptional',swap,j),[S+d for d in D.values()]))
 assert not any(key.startswith('danger') for C in scores for _,key in C)
