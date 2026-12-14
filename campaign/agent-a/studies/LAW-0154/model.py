"""Oxford 5452.2.11.5, one-based bundle labels, zero-based homogeneous coordinates."""
from itertools import product,combinations
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
seeds=(154,15407)
L=((1,0,1,1,-1),(1,0,-2,0,0),(0,1,1,-2,0),(-1,0,0,1,0),(-1,-1,0,0,1))
Q=((1,0,2,0,1),(1,0,0,0,1),(0,1,0,2,1),(0,1,0,0,1))
odd=(0,2,4,6,8,9)
factors=(2,2,2,2,4)
def add(*a):return tuple(map(sum,zip(*a)))
def neg(x):return tuple(-v for v in x)
def degree(name):
 if name=='U':return neg(degree('F25'))
 if name=='O':return (0,)*5
 if name[0]=='S':return add(L[int(name[1])-1],neg(L[int(name[2])-1]))
 return add(*(L[int(i)-1] for i in name[1:]))
def power(i,j,k):
 return tuple([int(t==i) for t in range(2)]+[0,0]+[2-j,j]+[0,0]+[int(t==k) for t in range(4)])
def eqs(seed):
 eq=[{} for _ in Q]
 for i,j,k in product(range(2),range(3),range(4)):
  e=power(i,j,k)
  if sum(e[h] for h in odd)%2!=1:continue
  for a,u in [(0,e),(2,e[2:4]+e[:2]+e[6:8]+e[4:6]+e[8:])]:
   v=int(sha256(str((seed,a,i,j,k)).encode()).hexdigest(),16)%79-39
   eq[a][u]=v or 1
 for a in (1,3):
  for i in range(2):
   eq[a][tuple(int(t in [a-1+i,8+(a-1)//2+2*i]) for t in range(12))]=1
 for a,f in enumerate(eq):
  for e in f:
   assert sum(e[h] for h in odd)%2==(a in (0,2))
   assert tuple(sum(e[j:j+n]) for j,n in zip((0,2,4,6,8),factors))==Q[a]
 return eq
def raw(p):
 import re,gzip
 b=Path(p).read_bytes()
 if b[:2]==b'\x1f\x8b':b=gzip.decompress(b)
 assert sha256(b).hexdigest()=='ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991'
 s=''.join(b.decode('latin1').split())
 def parse(t):return json.loads(t.replace('{','[').replace('}',']'))
 def sub(t):
  d=0
  for i,x in enumerate(t):
   if x=='{':
    if d==1:a=i
    d+=1
   if x=='}':
    d-=1
    if d==1:yield t[a:i+1]
    if d==0:return
 def field(t,k):return parse(next(sub('{'+t.split(k+'->')[1])))
 g=s.split('cicys=')[1].split('Num->5452,')[1]
 a=list(sub(g.split('Symmetries->')[1]))[10]
 m=list(sub(a))
 assert tuple(zip(*field(g,'Conf')))==Q
 def diag(n,F):return [[(-1 if i in F else 1)*int(i==j) for i in range(n)] for j in range(n)]
 assert parse(next(sub(m[0])))==[diag(12,odd)]
 assert parse(m[2])==[diag(4,(0,2))]
 r=s.split('linemodels=')[1].split('{Num->')[1486]
 assert r.startswith('{5452,2,11},') and ',ModelNumber->5,' in r
 assert tuple(zip(*field(r,'LineSum')))==L
 assert field(r,'WLine')==[[0],[1]] and field(r,'EquivStr')==[[0]]*4+[[1]]
 spec=r.split(',DownSpec->')[1].split(',HPairs')[0]
 def fields(k):
  return [''.join(a.split(',')) for n,a in re.findall(r'(?:(\d+)\*)?Subscript\['+re.escape(k)+r',([1-5](?:,[1-5])?)\]',spec) for _ in range(int(n or 1))]
 assert fields('"10"')==['2','3','3'] and fields('OverBar["5"]')==['24','35','45']
 assert fields('"H"')==fields('OverBar["H"]')==['25']
 from collections import Counter
 assert Counter(fields('"S"'))==dict(zip('13 15 25 31 34 35 41 42 52 54'.split(),[2,4,1,2,8,3,2,3,1,1]))
 print('VERIFIED Oxford row, equations, lifts, sectors and multiplicities')
if __name__=='__main__':
 import sys
 if len(sys.argv)>1:raw(sys.argv[1])
 else:
  print(json.dumps({seed:[{' '.join(map(str,e)):v for e,v in f.items()} for f in eqs(seed)] for seed in seeds},indent=1))
