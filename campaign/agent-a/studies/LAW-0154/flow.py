"""Primitive singlet monomials, unbroken supports and exact cuts."""
import csv,itertools as it,collections as co
from functools import cache
I='12345'
P=list(it.permutations(range(3)))
A=range(3)
def write(file,h):
 w=csv.writer(open(file+'.csv','w'),lineterminator='\n')
 w.writerow(h.split())
 return w.writerow
def read(f):return list(csv.DictReader(open(f+'.csv')))
def spec(r):return tuple(tuple(r[k].split()) for k in ('T','F','H','S','uncertain'))
def net(a,b=''):
 n,r=divmod(len(a)-len(b),5)
 assert r==0
 return tuple(a.count(i)-b.count(i)-n for i in I)
def allsets(s):
 for n in range(len(s)+1):yield from it.combinations(s,n)
def simple(S,a,b,seen=''):
 if a==b:
  yield ()
  return
 for x,y in S:
  if y==a and x not in seen+a:
   for rest in simple(S,x,b,seen+a):yield (x+y,)+rest
@cache
def flows(S,q):
 src=''.join(i*n for i,n in zip(I,q))
 dst=''.join(i*(-n) for i,n in zip(I,q))
 assert len(src)==len(dst)
 out=set()
 for p in set(it.permutations(dst)):
  for paths in it.product(*(simple(S,a,b) for a,b in zip(src,p))):
   m=tuple(sorted(sum(paths,())))
   adj={i:set() for i in I}
   for x,y in m:adj[y].add(x)
   for k,i in it.product(I,repeat=2):
    if k in adj[i]:adj[i]|=adj[k]
   if any(i in adj[i] for i in I):continue
   assert tuple(sum((x==i)-(y==i) for x,y in m)+v for i,v in zip(I,q))==(0,)*5
   out.add(m)
 return tuple(sorted(out,key=lambda m:(len(m),m)))
def cycles(S):return sorted({tuple(sorted((x+y,)+p)) for x,y in S for p in simple(S,x,y)},key=lambda m:(len(m),m))
def targets(T,F,h):
 for j in A:
  yield 'R'+str(j+1),net(F[j],h)
  yield 'reverse'+str(j+1),net(h,F[j])
 for i,j in it.product(A,repeat=2):
  yield 'U%d%d'%(i+1,j+1),net(T[i]+T[j],h)
  yield 'D%d%d'%(i+1,j+1),net(T[i]+F[j]+h)
  a,b=list(it.combinations(A,2))[j]
  yield 'B%d%d%d'%(i+1,a+1,b+1),net(T[i]+F[a]+F[b])
def ranks(d,k):
 return max(sum(d[k+str(i+1)+str(j+1)] for i,j in enumerate(p)) for p in P)
def active(forms,S):return {k:next((m for m in l if set(m)<=set(S)),None) for k,l in forms.items()}
def state(v):
 d={k:m is not None for k,m in v.items()}
 return ranks(d,'U'),ranks(d,'D'),sum(d['R'+str(j+1)] for j in A),any(d[k] for k in d if k[0]=='B')
@cache
def shortlist(T,F,H,S,O):
 ss=tuple(sorted(S+O))
 return any(all(any(all(flows(ss,net(T[i]+T[j],h) if k=='U' else net(T[i]+F[j]+h)) for i,j in enumerate(p)) for p in P) for k in 'UD') for h in H)
def mono(m):return '-' if m is None else '.'.join(m) or '1'
def show(L):return ' '.join(mono(m) for m in L) or '-'
def fmt(v,k):return '/'.join(' '.join(mono(v[k+str(i+1)+str(j+1)]) for j in A) for i in A)
