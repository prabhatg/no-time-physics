"""Index-only envelope for the Oxford GUT file."""
from extract import *
from itertools import combinations,combinations_with_replacement,permutations
import numpy as np
def data():
 s=read('GUTall.m','94f091b7b839b1806bc6f2db29b090aafc8789b108d3add8e5c15f65203f3c9d')
 g=s.split('LineBundleSums=')[1]
 geo={int(i):(ls(c),ls(m)) for i,c,m in re.findall(r'Num->(\d+),.*?C2->({.*?}),.*?Conf->({.*?}),Favour',s)}
 assert len(geo)==68
 keys=list(re.finditer(r'{(\d+),(\d+)}->',g))
 for n,k in enumerate(keys):
  i,m=map(int,k.groups())
  v=ls(g[k.end():keys[n+1].start()-1 if n+1<len(keys) else -2])
  if v:yield i,m,geo[i],np.array(v,dtype=np.int64)
def idx(geo):
 c,conf=geo
 dim=tuple(sum(row)-1 for row in conf)
 assert sum(dim)==len(conf[0])+3
 p={(0,)*len(dim):1}
 for col in zip(*conf):
  t=Counter()
  for a,h in p.items():
   for j,y in enumerate(col):
    if not y or a[j]==dim[j]:continue
    b=list(a);b[j]+=1
    t[tuple(b)]+=h*y
  p=t
 ints=[]
 for l in combinations_with_replacement(range(len(dim)),3):
  v=p.get(tuple(d-l.count(i) for i,d in enumerate(dim)),0)
  if v:ints.append((*l,v*len(set(permutations(l)))))
 def f(A):
  ans=A@np.array(c)
  for i,j,k,v in ints:ans+=2*v*A[...,i]*A[...,j]*A[...,k]
  assert (ans%12==0).all()
  return ans//12
 return f
def main():
 w=writer('index.csv','geometry order entry T F required flag')
 cnt=Counter()
 for i,m,geo,L in data():
  f=idx(geo)
  Y=L.transpose(0,2,1)
  assert not np.any(Y.sum(axis=1))
  u,v=zip(*combinations(range(5),2))
  T,F,S=[-f(x) for x in [Y,Y[:,u]+Y[:,v],Y[:,u]-Y[:,v]]]
  assert np.all(T.sum(axis=1)==3*m) and np.all(F.sum(axis=1)==3*m)
  for j,(t,z,s) in enumerate(zip(T.tolist(),F.tolist(),S.tolist()),1):
   flag='index' if min(t+z)<0 or any(x%m for x in t+z+s) else 'ok'
   cnt[flag]+=1
   t0=''.join(str(k+1)*(x//m) for k,x in enumerate(t)) if flag=='ok' else ''
   z0=' '.join(f'{a+1}{b+1}' for a,b,x in zip(u,v,z) for _ in range(x//m)) if flag=='ok' else ''
   e=' '.join(f'{a+1}{b+1}' if x>0 else f'{b+1}{a+1}' for a,b,x in zip(u,v,s) if x) if flag=='ok' else ''
   w.writerow([i,m,j,t0,z0,e,flag])
 print(cnt)
if __name__=='__main__':main()
