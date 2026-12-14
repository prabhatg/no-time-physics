from inputs import read
from itertools import product,combinations,permutations
from functools import cache
from collections import Counter
from pathlib import Path
import csv,hashlib
I='12345'
J=range(3)
def powerset(x):
 for n in range(len(x)+1):yield from combinations(x,n)
@cache
def net(src,dst=''):
 d,r=divmod(len(src)-len(dst),5)
 assert r==0
 return tuple(src.count(i)-dst.count(i)-d for i in I)
@cache
def cuts(S):
 out=[]
 for C in powerset(I):
  if len(C) in [0,5] or any(i in C and j not in C for i,j in S):continue
  out.append(([I.index(x) for x in C],{i+j for i,j in S if j in C and i not in C}))
 return out
@cache
def supports(S,q):
 A=set(S)
 for C,edges in cuts(S):
  n=sum(q[i] for i in C)
  if n<0:return False,frozenset()
  if n==0:A-=edges
 return True,frozenset(A)
def structural(m):
 return max(sum(m[3*i+j] for i,j in enumerate(p)) for p in permutations(J))
def flat(x):return ''.join('1' if b else '0' for b in x)
def fmt(x):return ' '.join(sorted(x)) or '-'
def missing(T,F,H,S):
 return ''.join(i for i in I if not any(e[0]==i for e in S) and not any(i in a for a in T+F+H))
@cache
def analyze(T,F,H,S):
 X=missing(T,F,H,S)
 Y=set();M=set()
 def permit(q,bag=None):
  ok,edges=supports(S,q)
  if bag is not None:bag.update(edges)
  return ok
 def u(t,r,s):return any(permit(net(t+r,h)) if s else not any(net(t+r,h)) for h in H)
 def d(t,f,s):return any(permit(net(t+f+h)) if s else not any(net(t+f+h)) for h in H)
 # Explicit loops, no short circuit for union of active arrows.
 for h in H:
  for t,r in product(T,T):permit(net(t+r,h),Y)
  for t,f in product(T,F):permit(net(t+f+h),Y)
  for f in F:permit(net(f,h),M)
 U=[u(t,r,True) for t,r in product(T,T)]
 D=[d(t,f,True) for t,f in product(T,F)]
 BU=[u(t,r,False) for t,r in product(T,T)]
 BD=[d(t,f,False) for t,f in product(T,F)]
 assert not X or not any(D)
 tff=any(permit(net(t+f+g)) for t,f,g in product(T,F,F))
 tttf=any(permit(net(t+r+p+f)) for t,r,p,f in product(T,T,T,F))
 bare4=any(not any(net(t+f+g)) for t,f,g in product(T,F,F))
 bare5=any(not any(net(t+r+p+f)) for t,r,p,f in product(T,T,T,F))
 gate='avoid' if X else 'shared' if Y&M else 'pass'
 return (gate,X or '-',fmt(Y),fmt(M),fmt(Y&M),flat(U),flat(D),structural(U),structural(D),structural(BU),structural(BD),int(tff),int(tttf),int(bare4),int(bare5))
@cache
def offsets(Q):
 return tuple(tuple(sum(d[j] for j in A) for d in Q) for A in powerset(tuple(range(len(Q[0])))))
def empty(Q,d):
 # all ambient pages empty iff every subset has some degree in [-n,-1]
 return all(any(1-sum(row)<=a-b<=-1 for a,b,row in zip(d,w,Q)) for w in offsets(Q))
def geometric(Q,L,j):
 Q=tuple(map(tuple,Q))
 a=[r[I.index(j)] for r in L]
 assert sum(sum(r)-1 for r in Q)==len(Q[0])+3 and len(Q)==len(L)
 return flat([empty(Q,a)]+[empty(Q,[x+r[I.index(i)] for x,r in zip(a,L)]) for i in I if i!=j])
def main():
 data=list(read())
 tables=[]
 for i,code,source,Q,L,T,F,H,S,O in data:
  for A in powerset(O):
   R=tuple(sorted(S+list(A)))
   tables.append((i,code,source,Q,L,T,F,H,S,O,R,len(A)==len(O),not A,analyze(tuple(T),tuple(F),tuple(H),R) if T else None))
 print('graph completions before empty page tests',len(tables))
 totals=Counter();full=Counter();per={};lead=[];safety=[]
 with open('rows.csv','w') as f:
  w=csv.writer(f,lineterminator='\n')
  head='row model source max min S gate avoided Y M intersection U D rankU rankD bareU bareD TFF TTTF bareTFF bareTTTF pages cert'.split()
  w.writerow(head)
  for i,code,source,Q,L,T,F,H,S,O,R,hi,lo,result in tables:
   if not T:
    w.writerow([i,code,source]+['']*(len(head)-3))
    continue
   gate,X,Y,M,shared,u,d,ru,rd,bu,bd,b,c,b0,c0=result
   pages={x:geometric(Q,L,x) for x in X.strip('-')}
   cert=''.join(k for k,v in pages.items() if v=='11111')
   w.writerow([i,code,source,int(hi),int(lo),fmt(R),*result,' '.join(k+':'+v for k,v in pages.items()) or '-',cert or '-'])
   if source=='control':
    assert '3' in cert and gate=='avoid'
    print('LAW-0155',i,'avoids',X,'pages',pages,'shared',shared)
    continue
   per.setdefault(i,set()).add(gate)
   for label,active in [('upper',hi),('lower',lo),('completions',True)]:
    if not active:continue
    z=label+' '
    totals[z+gate]+=1
    if cert:totals[z+'empty']+=1
    if gate=='pass':
     for key,cond in [('down',rd),('down noTFF',rd and not b),('bare down noTFF',bd and not b),('bare down noTFF noTTTF',bd and not b and not c),('any up down noTFF',ru and rd and not b),('bare up down noTFF',bu and bd and not b),('rank33',ru==rd==3),('rank33 noTFF',ru==rd==3 and not b),('bare down noBareTFF',bd and not b0)]:
      if cond:totals[z+key]+=1
     full[label,ru,rd,b,c]+=1
   if hi and gate=='pass' and rd and not b:
    lead.append((i,code,ru,rd,bu,bd,c,c0))
 print('totals',sorted(totals.items()))
 print('per row gates',sorted(Counter('/'.join(sorted(q)) for q in per.values()).items()))
 print('upper passing textures (up,down,TFF,TTTF)',sorted((k[1:],v) for k,v in full.items() if k[0]=='upper'))
 print('upper down noTFF (row,code,U,D,bare U,bare D,TTTF,bare TTTF) sample',lead[:5])
 print('row table sha256',hashlib.sha256(Path('rows.csv').read_bytes()).hexdigest())
if __name__=='__main__':main()
