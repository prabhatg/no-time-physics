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
def score():
 records=[r for r in read('charges') if r['source']=='SM' and shortlist(*spec(r))]
 assert len(records)==305
 groups=co.defaultdict(list)
 for r in records:groups[spec(r)].append(r)
 wp=write('paths','pattern query primitiveMonomials')
 wg=write('patterns','pattern rows T F H definite formal minCut minCuts maxUpBlocked maxDownBlocked cutsKeepingUp cutsKeepingBoth supports bothRank3 minR maxR Rcost Bcost')
 wr=write('rows','row model pattern T F H definite formal pathKey R1 R2 R3 U D minCut minCuts cutWithRanks firstObstruction status')
 wa=write('supports','pattern active R1 R2 R3 U D Bexample')
 wc=write('cut','pattern remove rankU rankD')
 res=[];tot=co.Counter()
 for n,((T,F,H,S,O),rs) in enumerate(groups.items(),1):
  g='P%02d'%n
  h,=H
  s=tuple(sorted(S+O))
  d={k:flows(s,q) for k,q in targets(T,F,h)}
  for k,L in d.items():wp([g,k,show(L)])
  wp([g,'cycles',show(cycles(s))])
  counts=co.Counter();cuts=[];reach=[]
  costs=[];bc=[]
  for cut in allsets(s):
   a=tuple(x for x in s if x not in cut)
   v=active(d,a)
   u,w,r,b=state(v)
   counts['all']+=1
   if not r:
    if not cuts or len(cut)==len(cuts[0]):
     cuts.append(cut);wc([g,mono(cut),u,w])
    counts['maxU']=max(counts['maxU'],u)
    counts['maxD']=max(counts['maxD'],w)
    counts['upBlocked']+=u==3
   if u==w==3:
    counts['both']+=1;reach.append(r)
    counts['escape']+=r==0
    assert b and r
    best=min((len(m),k,m) for k,m in v.items() if k[0]=='B' and m!=None)
    bc.append(best[0])
    R=[v['R'+str(j+1)] for j in A]
    costs.append(min(len(m) for m in R if m!=None))
    wa([g,mono(a),*map(mono,R),fmt(v,'U'),fmt(v,'D'),best[1]+'='+mono(best[2])])
  v=active(d,s)
  args=[' '.join(x) for x in (T,F,H,S,O)]
  wg([g,len(rs),*args,len(cuts[0]),show(cuts),*(counts[k] for k in ['maxU','maxD','upBlocked','escape','all','both']),min(reach),max(reach),max(costs),max(bc)])
  for r in rs:
   res.append([int(r['row']),r['model'],g,*args,g,*(mono(v['R'+str(j+1)]) for j in A),fmt(v,'U'),fmt(v,'D'),len(cuts[0]),show(cuts),'NONE','up rank <= '+str(counts['maxU'])+' if all replacements blocked','VERIFIED'])
  for k in ('all','both','upBlocked','escape'):
   tot[k]+=counts[k];tot[k+'Weighted']+=counts[k]*len(rs)
 for row in sorted(res):wr(row)
 print('rows',len(records),'patterns',len(groups),sorted(tot.items()))
if __name__=='__main__':score()
