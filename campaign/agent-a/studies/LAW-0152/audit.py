"""Independent Z3 integer checks on all base and uncertain completions."""
from scan import *
import z3 as z
import contextlib,io
def audit():
 # Do not use the Floyd-Warshall distances or any path-length upper bound as constraints.
 n=z.Ints(' '.join('s'+x for x in (i+j for i in I for j in I if i!=j)))
 variables=dict(zip((i+j for i in I for j in I if i!=j),n))
 total=sum(n)
 p=z.SolverFor('QF_LIA')
 p.add(*(x>=0 for x in n))
 got=Counter()
 for row in csv.DictReader(open('charges.csv')):
  if not row['T']:continue
  t,f,h,s,o,preferred=[tuple(row[k].split()) for k in ('T','F','H','S','uncertain','preferred')]
  for ex in subsets(o):score(t,f,h,tuple(sorted(s+ex)),preferred)
 grouped={}
 for (s,q),v in queries.items():grouped.setdefault(s,[]).append((q,v))
 for s,items in grouped.items():
  p.push()
  p.add(*(x==0 for k,x in variables.items() if k not in s))
  for q,v in items:
   p.push()
   for k,t in zip(I,q):
    p.add(t+sum(x for (i,j),x in variables.items() if i==k)==sum(x for (i,j),x in variables.items() if j==k))
   if v==INF:
    assert p.check()==z.unsat
    got['excluded']+=1
   else:
    assert p.check(total==v)==z.sat
    assert p.check(total<v)==z.unsat
    got['minimum']+=1
   p.pop()
  p.pop()
 print('VERIFIED Z3 independent unbounded charge systems',len(queries),'graphs',len(grouped),sorted(got.items()))
 # A synthetic control satisfying all four, and a control requiring a 4-step path
 for r in csv.DictReader(open('gut.csv')):
  if r['envelope']=='open':break
 j=int(r['witnessRelation']);h=r['exampleH']
 s=tuple(open('relations.txt').read().splitlines()[j].split())
 a=next(k for k in csv.DictReader(open('index.csv')) if all(k[u]==r[u] for u in ['geometry','order','entry']))
 t,f=tuple(a['T']),tuple(a['F'].split())
 result=score(t,f,(h,),s,(h,h))
 print('VERIFIED abstract positive control only',t,f,h,s,result)
 assert result[0]=='PASS'
 assert cost(('21','32','43','54'),net('1','5'))==4
 print('VERIFIED chain 1 to 5 needs four insertions')
if __name__=='__main__':audit()
