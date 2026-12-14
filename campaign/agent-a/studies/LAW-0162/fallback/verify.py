"""Independent checks of the retained signatures, parity, ratio and open-cone exclusions."""
from itertools import combinations,product
from fractions import Fraction as F
from math import isqrt,gcd
import z3 as z
import csv
from collections import Counter
L=(-1,-1,1,1)
def add(x,y,k=1):return tuple(a+k*b for a,b in zip(x,y))
def chi(v):return sum(v)+sum(a*b*c for a,b,c in combinations(v,3))
def c2(v,j):return -2*sum(v[a]*v[b] for a,b in combinations([i for i in range(4) if i!=j],2))
M,N,A,B,C=z.Ints('M N A B C')
def check(msg,*args):
 s=z.Solver();s.add(*args)
 r=s.check()
 print(msg,r)
 assert r==z.unsat
check('open cone',B>=2,A-B<=40,A>21*B)
check('N bound',M>N,N>=4,N*(2*M-N)<=20)
check('M bound',M>N,N>=1,M>10,N*(2*M-N)<=20)
check('Wilson Z2 cannot distinguish three weights',A>=0,A<2,B>=0,B<2,C>=0,C<2,z.Distinct(A,B,C))
bits=list(product(range(2),repeat=4))
for y in bits:
 if sum(y)%2==0:assert chi(y)%2==0
 for x in bits:
  b=add(add(x,x),y)
  assert (chi(add(x,L))+chi(add(x,L,-1))+chi(y)-chi(b))%2==0
print('even parity truth table',len(bits),'rank four',len(bits)**2)
eps=4*F(21,661)**2
print('sample epsilon squared',eps)
assert eps<F(1,21)
slopes=[(m,n) for n in range(1,4) for m in range(n+1,11) if gcd(m,n)==1 and m*n%2==0 and n*(2*m-n)<=20]
for m,n in slopes:
 d=m*m-m*n+n*n
 assert isqrt(d)**2!=d
 print('ray',m,n,'nonsquare',d)
counts=Counter()
for row in csv.reader(open('survivors.csv')):
 m,n,r,h,*a=map(int,row)
 blocks=[tuple(a[i:i+4]) for i in range(0,len(a),4)]
 assert (m,n) in slopes and all(m*sum(t[:2])+n*sum(t[2:])==0 for t in blocks)
 roots=([add(blocks[0],L),add(blocks[0],L,-1)]+blocks[1:]) if h else blocks
 assert len(roots)==r and list(map(sum,zip(*roots)))==[0]*4
 assert all(sum(c2(v,j) for v in roots)+4*(1-h)<=24 for j in range(4))
 assert sum(map(chi,roots))==-3
 counts[r,h]+=1
 if r!=5:continue
 if h:assert chi(roots[0])+chi(roots[1])==0
 assert sorted(map(chi,blocks[h:]))==[-3]+[0]*(4-2*h)
 line=next(i for i,v in enumerate(blocks) if i>=h and chi(v)==-3)
 q=[1]*len(blocks);q[0]+=h
 for i,j in combinations(range(len(roots)),2):
  assert sum(chi(add(u,v)) for u,v in combinations(roots,2))==-3
  bi=max(0,i-h);bj=max(0,j-h)
  # Equality modulo shared determinant, tested even if the two rows coincide.
  s=z.Solver()
  for k in range(len(blocks)):
   s.add(2*int(k==line)-int(k==bi)-int(k==bj)==q[k]*M)
  assert s.check()==z.unsat
print('survivors rank by inserted E',sorted(counts.items()))
assert counts[5,1]==8 and counts[5,0]==16 and counts[4,1]==0
print('forbidden up charges',10*(counts[5,0]+counts[5,1]))
