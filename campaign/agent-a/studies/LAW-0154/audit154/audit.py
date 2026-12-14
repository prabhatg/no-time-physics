from itertools import combinations, product
from math import comb,prod
L=[[1,1,0,-1,-1],[0,0,1,0,-1],[1,-2,1,0,0],[1,0,-2,1,0],[-1,0,0,0,1]]
Q=[[1,1,0,0],[0,0,1,1],[2,0,0,0],[0,0,2,0],[1,1,1,1]]
D=[1,1,1,1,3]
def degree(w):
 return [sum((1 if i>0 else -1)*l[abs(i)-1] for i in w) for l in L]
def page(w):
 v=degree(w)
 for m in range(5):
  for J in combinations(range(4),m):
   d=[k-sum(row[j] for j in J) for k,row in zip(v,Q)]
   n=prod(comb(x+a if x>=0 else -x-1,a) for x,a in zip(d,D))
   q=sum(a for x,a in zip(d,D) if x<0)
   if n:yield J,d,q-m,n
M={'S54':[5,-4],'F24':[2,4],'Hu':[-2,-5],'S13':[1,-3],'T3':[3],'F35':[3,5],'T1':[1],'F15':[1,5]}
# Invariant equations have signs (-,+,-,+); coordinates x_1,...,x_12 in ambient order.
neg={0,2,4,6,8,9}
ek={0,2}
def raw(path):
 import gzip, json, hashlib
 from pathlib import Path
 p=Path(path)
 b=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()
 assert hashlib.sha256(b).hexdigest()=='ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991'
 t=''.join(b.decode('latin1').split())
 row=t.split('linemodels=')[1].split('{Num->')[1486]
 assert row.startswith('{5452,2,11},') and ',ModelNumber->5,' in row
 def num(s):return json.loads(s.translate(str.maketrans('{}','[]')))
 assert num(row.split('LineSum->')[1].split(',IsSM')[0])==L
 assert 'WLine->{{0},{1}},EquivStr->{{0},{0},{0},{0},{1}},DownSpec->' in row
 g=t.split('cicys=')[1].split('Num->5452,')[1]
 assert num(g.split('Conf->')[1].split(',Symmetries')[0])==Q
 def subs(s):
  depth=0
  for n,x in enumerate(s):
   if x=='{':
    if depth==1:i=n
    depth+=1
   elif x=='}':
    depth-=1
    if depth==1:yield s[i:n+1]
    if depth==0:break
 parts=list(subs(list(subs(g.split('Symmetries->')[1]))[10]))
 def diag(n,I):return [[(-1 if i in I else 1) if i==j else 0 for i in range(n)] for j in range(n)]
 assert num(next(subs(parts[0])))==[diag(12,neg)]
 assert num(parts[2])==[diag(4,ek)]

def polys(k,n):
 if n==1:yield (k,)
 else:
  for j in range(k+1):
   for p in polys(k-j,n-1):yield (j,)+p
def mono(k,a):
 if k>=0:yield from polys(k,a+1)
 else:
  for p in polys(-k-a-1,a+1):yield tuple(-1-i for i in p)
def reps(label):
 for J,d,n,m in page(M[label]):
  if n!=1:continue
  q=tuple(a if x<0 else 0 for x,a in zip(d,D))
  for pp in product(*(mono(x,a) for x,a in zip(d,D))):
   p=sum(pp,())
   parity=(sum(p[i] for i in neg)+len(set(J)&ek))%2
   yield J,p,q,parity
def trace(*inputs):
 E=sum((r[0] for r in inputs),())
 if sorted(E)!=list(range(4)):return 0
 if [sum(x) for x in zip(*(r[1] for r in inputs))]!=[-1]*12:return 0
 assert tuple(sum(x) for x in zip(*(r[2] for r in inputs)))==tuple(D)
 # Write all Cech directions first, then the Koszul wedge.
 order=[i for J,p,q,c in inputs for i in [i for i,m in enumerate(q) for _ in range(m)]+[5+j for j in J]]
 return (-1)**sum(a>b for a,b in combinations(order,2))
def sub(J):
 return {A for r in range(len(J)+1) for A in combinations(J,r)}
def union(X,Y):
 return {tuple(sorted(a+b)) for a,b in product(X,Y) if not set(a)&set(b)}
def main():
 W={}
 for label,w in M.items():
  g=list(page(w))
  print(label,[(J,n,m) for J,d,n,m in g])
  assert not any(set(K)<set(J) and n+1==m for J,d,n,p in g for K,e,m,q in g)
  W[label]=set().union(*(sub(r[0]) for r in reps(label)))
 assert not list(page(M['T1'])) and not list(page(M['F15']))
 for chars in [(1,1,0),(1,0,0),(0,0,0),(0,1,0)]:
  a,b,c=[next(r for r in reps(lab) if r[3]==par) for lab,par in zip(('S54','F24','Hu'),chars)]
  coef=trace(a,b,c)
  assert coef==(-1 if chars[0]==chars[1] else 0)
  print('S54 F24 Hu parity bits, residue',chars,coef)
 fields=['T3','S13','F35','F24']
 for order in [fields,list(reversed(fields))]:
  inputs=[W[k] for k in order]
  # Products and primitives use only disjoint indices and deletions.
  for pair in ((0,1),(1,2)):
   u,v=pair
   out=union(inputs[u],inputs[v])
   for k in range(4):
    if k not in pair:out=union(out,inputs[k])
   assert max(map(len,out))==3
   print('quartic',order,'pair',pair,'largest wedge',max(map(len,out)))
 # Null-test adversary. A disjoint index would evade the proof.
 assert (0,1,2,3) in union(W['S13'],sub((0,)))
 print('VERIFIED')
if __name__=='__main__':
 import sys
 if len(sys.argv)>1:raw(sys.argv[1])
 main()
