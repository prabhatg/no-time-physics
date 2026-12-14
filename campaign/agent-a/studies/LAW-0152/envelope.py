"""Explore all directed singlet reachability relations extending index-forced edges."""
from scan import *
import numpy as np
def closure():
 n=np.arange(1<<20,dtype=np.uint32)
 edge=list(permutations(range(5),2))
 r={(i,j):(n>>k)&1 for k,(i,j) in enumerate(edge)}
 ok=np.ones(len(n),dtype=np.uint32)
 for i,j,k in permutations(range(5),3):ok&=1-(r[i,j]&r[j,k]&(1-r[i,k]))
 order=n[ok>0]
 assert len(order)==6942
 return [' '.join(I[j]+I[i] for k,(i,j) in enumerate(edge) if v>>k&1) for v in order.tolist()]
R=closure()
ALL=(1<<len(R))-1
edges={j+i:sum(1<<k for k,r in enumerate(R) if j+i in r) for i,j in permutations(I,2)}
def meet(L):
 x=ALL
 for b in L:x&=b
 return x
def join(L):
 x=0
 for b in L:x|=b
 return x
cuts=[(u,join(edges[j+i] for i in u for j in I if j not in u)) for u in subsets(I) if 0<len(u)<5]
@cache
def yes(q):return meet(x for u,x in cuts if sum(q[int(i)-1] for i in u)>0)
for s,m in edges.items():assert yes(net(s[1],s[0]))==m
def full(M):return join(meet(M[i][j] for i,j in enumerate(p)) for p in perm)
@cache
def up(T,h):return full(mask(T,T,lambda a,b:yes(net(a+b,h))))
@cache
def down(T,F,h):return full(mask(T,F,lambda a,b:yes(net(a+b+h))))
@cache
def tests(T,F):
 a=full(mask(T,T,lambda a,b:join(yes(net(a+b,h)) for h in pairs)))
 d=full(mask(T,F,lambda a,b:join(yes(net(a+b+h)) for h in pairs)))
 b=ALL^join(yes(net(t+f+g)) for t,f,g in product(T,F,F))
 c=0 if any(not any(net(t+u+v+f)) for t,u,v,f in product(T,T,T,F)) else ALL
 w=join(up(T,h)&down(T,F,h) for h in pairs)
 return a,d,b,c,w
def main():
 counts=Counter()
 out=writer('gut.csv','geometry order entry status envelope firstOpen exampleH witnessRelation')
 for r in csv.DictReader(open('index.csv')):
  i,m,j,T,F,S,flag=r.values()
  reason='descent';firstOpen='-';choice=idx='-'
  if flag=='ok':
   F=tuple(F.split())
   cand=meet(edges[e] for e in S.split())
   assert cand
   for test,valid in zip(('a_up','a_down','b','c','d'),tests(T,F)):
    if firstOpen=='-' and (cand&~valid):firstOpen=test
    cand &=valid
    if not cand:
     reason=test;break
   else:
    reason='open'
    idx=(cand&-cand).bit_length()-1
    choice=next(h for h in pairs if (up(T,h)&down(T,F,h))>>idx&1)
  counts[reason]+=1
  out.writerow([i,m,j,'UNRESOLVED' if reason in ('descent','open') else 'CONDITIONAL',reason,firstOpen,choice,idx])
 print('VERIFIED transitive relations',len(R),'GUT input',sum(counts.values()))
 print('CONDITIONAL allowed completions by last attainable gate',sorted(counts.items()))
 open('relations.txt','w').write('\n'.join(R)+'\n')
if __name__=='__main__':main()
