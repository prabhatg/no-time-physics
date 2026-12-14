"""Exploratory test. Wilson projected baryon and lepton couplings and Yukawas."""
from koszul import *
import sympy as sp
def pattern(a,b):return {(1,0):a,(1,1):b}
def dual(h):return {(3-q,k):v for (q,k),v in h.items()}
expected={n:pattern(1,1) for n in ('T3','T4','T5','F12','S21')}
expected['F45']=pattern(2,2)
for i in '45':
 expected['F3'+i]={(1,1):1,(2,1):1}
 expected['S'+i+'2']=pattern(4,4)
 expected['S'+i+'3']=pattern(2,2)
 expected['S'+i+('4' if i=='5' else '5')]={**pattern(1,2),**dual(pattern(1,2))}
for n in list(expected):
 if n[0]=='S' and n[1:] not in ('45','54'):expected['S'+n[2]+n[1]]=dual(expected[n])
def split(seed):
 H={}
 for n,l,t in fields():
  vals=hom(l,t,seed)
  assert vals==expected.get(n,{}),(n,vals)
  H[n]=vals
  if len({i for i,j in vals})>1:
   b,A=page(l,t,seed)
   assert not any(A.values())
   assert not any(set(J)<set(I) and b[I,m][0]+1==b[J,k][0] for I,m in b for J,k in b)
 print('seed',seed,'all 35 field blocks pass. h1 End invariant',sum(h.get((1,0),0) for n,h in H.items() if n.startswith('S')))
 assert sum(h.get((1,0),0) for n,h in H.items() if n.startswith('S'))==15
 for bits in product([0,1],repeat=5):
  active=tuple(2*i+j for i,j in enumerate(bits[:4]))
  big=range(8+3*bits[4],11+3*bits[4])
  allowed=set(active)|set(big)
  M=sp.Matrix([[sum(c for m,c in poly(i,seed) if m[j] and all(k in allowed or not a for k,a in enumerate(m))) for j in big] for i in range(6)])
  assert M.rank()==3
 print('fixed components tested',32)
def addmon(*rows):
 assert len(set(i for I,m in rows for i in I))==sum(len(I) for I,m in rows)
 return tuple(sorted(i for I,m in rows for i in I)),plus(*(m for I,m in rows))
def one(n,ch,t=1):
 l,w=next((l,w) for name,l,w in fields() if name==n)
 b,A=page(l,w)
 assert not any(A.values())
 key,=[k for k in b if b[k]==(t,ch)]
 return key
top=(tuple(range(6)),(-1,)*14)
for a,b in [('4','5'),('5','4')]:
 for g in [0,1]:
  assert addmon(one('T3',g),one('T'+a,1-g))==one('F3'+a,1,2)
  assert addmon(one('T'+a,g),one('F12',1-g),one('F3'+b,1))==top
print('up and down nonzero controls 4+4')
for seed in [1,2]:
 split(seed)
 B,A=page(plus(L[3],L[4]),0,seed)
 for chi in [0,1]:
  cols=[j for j,w in B.items() if w==(1,chi)]
  def evaluate(i,j,k):return int(addmon(one('T3',i),one('F12',j),k)==top) if k[0]==(4,5) else 0
  pairs=[(i,i^chi) for i in [0,1]]
  base=rank([A[k] for k in cols])
  gains=[]
  for indices in [(0,),(1,),(0,1)]:
   extended=[{**A[k],**{((10+i,),()):evaluate(*pairs[i],k) for i in indices}} for k in cols]
   gains.append(rank(extended)-base)
  print('F45 parity',chi,'kernel',len(cols)-base,'individual and combined ranks',gains)
  assert gains==[1,1,2-chi]
 print('VERIFIED UDD nonzero and rank of doublet -> Q d^c at split = 4')
