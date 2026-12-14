"""Only row 1788, after the graph and page pre-screen."""
import csv
from inputs import read
from smooth import equations
from itertools import combinations,product,permutations
from math import prod
from sympy import Matrix
A=(0,1,2,3,4)
zero=(0,0)
weak=(0,1)
chars=list(product(range(2),repeat=2))
def mono(n):
 return [(n-j,j) for j in (range(n+1) if n>=0 else range(n+1,0))]
def data(d):
 # (Koszul mask, five Laurent pairs); q = ambient Cech degree minus mask size
 out={}
 for mask in ((),(0,),(1,),(0,1)):
  b=[k-len(mask) for k in d]
  q=sum(k<0 for k in b)-len(mask)
  for m in product(*map(mono,b)):out[mask,m]=q
 return out
def eig(c,h):
 a,b=h
 out=[]
 for v in sorted(c):
  mask,m=v
  if (sum(j for i,j in m)+(1 in mask))%2!=a:continue
  w=tuple(sorted(1-j for j in mask)),tuple((j,i) for i,j in m)
  s=(-1)**(b+sum(i<0 for i,j in m)+(len(mask)==2))
  if v<w:out.append({v:1,w:s})
  if v==w and s==1:out.append({v:1})
 return out
def active(d,h):
 c=data(d)
 return [u for u in eig(c,h) if c[min(u)]==1]
def mul13(d,seed):
 c=data(d)
 D=equations(seed)
 s=[k for k,v in c.items() if v==1];t=[k for k,v in c.items() if v==2]
 assert (len(t),len(s))==(12,16)
 def entry(y,x):
  (i,),u=x;_,v=y
  z=tuple(b-a for (a,_),(b,_) in zip(u,v))
  return D[i].get(tuple(1-b for b in z),0)
 M=Matrix([[entry(y,x) for x in s] for y in t])
 assert M.rank()==12
 print(seed,'F13 domain,target,rank',len(s),len(t),12)
def tr(X,Y,Z):
 # Fiber order 12534 even, Cech negative factors (2;1,3,5;4) even.
 n=0
 for u,v,w in product(X,Y,Z):
  assert (u[0],v[0],w[0])==((),(0,1),())
  if all(all(sum(z)==-1 for z in zip(a,b,c)) for a,b,c in zip(u[1],v[1],w[1])):n+=X[u]*Y[v]*Z[w]
 return n
def main():
 rows=list(csv.DictReader(open('rows.csv')))
 row,= [r for r in rows if r['row']=='1788']
 assert row['gate']=='pass' and row['TFF']==row['TTTF']=='0' and row['D']=='011000000'
 i,code,_,Q,K,T,F,H,S,O=list(read())[1787]
 assert code=='7447.4.2.3' and Q==[[1,1]]*5 and S=='14 15 24 35 54'.split() and O==[]
 L=list(zip(*K))
 assert not any(map(sum,K)) and all(sum(l)==0 for l in L)
 C2=[-2*sum(l[j]*l[k] for l in L for j,k in combinations(A,2) if i not in (j,k)) for i in A]
 chi=2*sum(prod(l[j] for j in c) for l in L for c in combinations(A,3))
 assert C2==[20,12,20,12,8] and chi==-12
 assert [24-v for v in C2]==[12*int(i not in (0,2))+4*int(i not in (1,3)) for i in A]
 print('slope zero at equal radii, C2 and index',C2,chi)
 t={f'T{i+1}':k for i,k in enumerate(L)}
 f={f'F{i+1}{j+1}':tuple(a+b for a,b in zip(L[i],L[j])) for i,j in combinations(A,2)}
 s={f'S{i+1}{j+1}':tuple(a-b for a,b in zip(L[i],L[j])) for i,j in permutations(A,2)}
 for seed in (156,15607):mul13(f['F13'],seed)
 fields=t|f|s|{'U':tuple(-x for x in f['F34'])}
 groups={}
 for name,d in fields.items():
  if name=='F13':continue
  c=data(d)
  if not c:continue
  # Verify that all nonzero total-degree-one summands survive.
  assert not any(c[u]+1==c[v] and len(u[0])>len(v[0]) for u,v in product(c,repeat=2))
  reps=[active(d,h) for h in chars]
  dims=list(map(len,reps))
  assert sum(dims)==sum(x==1 for x in c.values())
  if sum(dims):
   print(name,dims)
   groups[name]=dims
 assert {k:v[0] for k,v in groups.items() if k.startswith('S') and v[0]}=={'S'+k:n for k,n in zip(S,[1,2,4,3,1])}
 assert {k:v for k,v in groups.items() if k.startswith(('T','F','U'))}=={'T1':[1]*4,'T2':[1]*4,'T3':[1]*4,'F25':[2]*4,'F34':[0,1,1,1],'U':[0,1,1,1]}
 for W in chars[1:]:
  Z,=active(f['F34'],W)
  for ty,q,l in [('down',W,zero),('lepton',zero,W)]:
   X,=active(t['T1'],q);Y=active(f['F25'],l)
   ans=[tr(X,y,Z) for y in Y]
   assert any(ans)
   print(W,ty,'T1 F25 H34',ans)
   for other in chars:
    if other==l:continue
    assert not any(tr(X,y,Z) for y in active(f['F25'],other))
 print('all 36 mismatched-character components vanish')
if __name__=='__main__':main()
