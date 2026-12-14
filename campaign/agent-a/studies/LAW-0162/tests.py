"""Independent arithmetic enumeration by Z3 Presburger constraints."""
import z3 as z
from itertools import product
from collections import Counter
from ast import literal_eval
print('Z3',z.get_version_string())
def times(a,b):return a*b*(a+b)
def one(i,j):return i*(i+2*j)
def sec(i,j):return (i+1)*(i+2)*(j+1)*(j+2)//4 if min(i,j)>=0 else 0
n=0
def verify(tag,res,*data):
 global n
 s=z.Solver();s.set(timeout=15000);s.add(*data)
 r=s.check();assert r==res,(tag,r)
 print(tag,r)
 n+=1
u,v,r,s,k=z.Ints('u v r s k')
verify('charge bound',z.unsat,6*u<=2*u+3,2*u+3<=6*(u+3),z.Or(u< -3,u>0))
verify('cancellation',z.unsat,r<0,s>0,r+k==s+k)
verify('monad source mismatch',z.unsat,k>=1,r>=1,9*k+r<=9)
verify('mirror projection',z.unsat,k<=4,r>=9-k,r+6<=9)
verify('rank transport',z.unsat,k>=0,k+11<=11,k>0)
verify('singular control',z.sat,u==0,v==0,r>0,s<0)
found=[]
for a,b in product(range(-3,1),repeat=2):
 if (a-b)%3:continue
 X,Y=a+3,b+3
 m=list(product(range(a,X+1),range(b,Y+1)))
 t=[z.Int('n%d'%i) for i in range(16)]
 S=z.Solver();S.set(timeout=15000)
 S.add(sum(t)==6,*[q>=0 for q in t],*[q%3==0 for q,(i,j) in zip(t,m) if (i-j)%3])
 for i in [0,1]:S.add(sum(n*p[i] for p,n in zip(m,t))==2*[a,b][i]+3)
 S.add(sum(n*times(*p) for p,n in zip(m,t))==times(a,b)+times(X,Y)-18)
 for l in [1,-1]:S.add(one(*[a,b][::l])+one(*[X,Y][::l])-sum(n*one(*p[::l]) for p,n in zip(m,t))<=24)
 count=0
 while True:
  status=S.check();n+=1
  if status==z.unsat:break
  assert status==z.sat
  vals=[S.model()[q].as_long() for q in t]
  B=tuple(p for p,j in zip(m,vals) for _ in range(j))
  found.append(((a,b),(X,Y),B))
  S.add(z.Or(*[q!=u for q,u in zip(t,vals)]));count+=1
 print('row',a,b,count,'exhausted',status)
from relation import scan
from contextlib import redirect_stdout
import io
out=io.StringIO()
with redirect_stdout(out):scan(3,3)
target=[literal_eval(t[10:].replace(') (','), ('))[:3] for t in out.getvalue().splitlines() if t.startswith('candidate')]
assert sorted(target)==sorted(found) and len(found)==7
for i,(A,C,B) in enumerate(target,1):
 d=sum(sec(-a,-b) for a,b in B)
 print(i,'dual sections',d,'kill' if d>9 else 'forced mirrors >=',max(0,9-d))
 assert (d>9)==(i in [1,2,5,7])
 if d<9:
  for j in range(9):
   # Allow any distinct Wilson set, with a specified first surviving mirror in each rotated order.
   unseen=[z.Bool('absent'+str(l)) for l in range(9)]
   verify('cannot miss all %d %d'%(i,j),z.unsat,z.PbGe([(q,1) for q in unseen],9-d),*[z.Not(unseen[(j+l)%9]) for l in range(6)])
print('total solver calls',n)
