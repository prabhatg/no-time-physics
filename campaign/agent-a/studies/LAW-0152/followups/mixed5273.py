"""Charge envelopes for the literature spectrum on the Higgs locus.
Place this directory one level below the LAW-0152 scan."""
from pathlib import Path
import sys
from itertools import combinations,combinations_with_replacement,product
from collections import Counter
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from scan import score
T=tuple('234')
F=('15','25','25')
H=('23','24','34')
M=[(2,2,1,1,-2,-2),(-2,-1,0,0,1,1),(0,-1,-2,0,1,1),(0,-1,0,-2,1,1),(0,1,1,1,-1,-1)]
C=[[1,1,0,0,0],[0,0,0,0,2],[0,0,1,1,0],[0,0,1,1,0],[1,0,1,0,1],[0,1,0,1,1]]
def chi(v):
 z=0
 for J in product(range(2),repeat=5):
  d=[x-sum(i*j for i,j in zip(q,J)) for x,q in zip(v,C)]
  z+=(-1)**sum(J)*prod(x+1 for x in d)*prod(x+2 for x in d[-2:])//4
 assert z%2==0
 return z//2
A=Counter('23 32 24 42 34 43'.split())
for a,b in combinations(range(5),2):
 z=chi([x-y for x,y in zip(M[a],M[b])])
 if z:A[str(b+1)+str(a+1) if z>0 else str(a+1)+str(b+1)]+=abs(z)
assert A==Counter({'21':4,'51':1,'35':2,'45':2,'23':1,'32':1,'24':1,'42':1,'34':1,'43':1})
print('VERIFIED guaranteed multiplicities',sorted(A.items()))
assert sum(A.values())==15
B=[a+b for a,b in combinations('12345',2)]
stat=Counter()
for x,y in combinations_with_replacement(B,2):
 S=tuple(sorted(set(A)|{x,x[::-1],y,y[::-1]}))
 r=score(T,F,H,S,('23','23'))
 assert r[3]==3 and int(r[7])==1 and int(r[8])==0
 assert r[9:11]==('1','0') and r[11]=='111/111/111'
 stat[(r[0],r[4])]+=1
 print(x,y,r[0],r[4],r[7],r[8])
print('VERIFIED bounds',sorted(stat.items()))
