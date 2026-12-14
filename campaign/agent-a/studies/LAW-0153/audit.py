"""Independent arithmetic certificates. Every degree is allowed."""
from paths import *
import z3 as z
from collections import Counter
checks=Counter()
def verify(label,expected,*constraints):
 s=z.Solver();s.add(*constraints)
 val=s.check()
 assert val==expected,(label,val,s.model() if val==z.sat else '')
 checks[label,str(expected)]+=1
def mons(txt):
 return [Counter([] if w=='1' else w.split('.')) for w in txt.split() if w!='-']
def covers(x,m):return z.And(*(x[e]>=v for e,v in m.items()))
def eqs(x,q):
 return [q[i]+sum((int(e[0]==k)-int(e[1]==k))*v for e,v in x.items())==0 for i,k in enumerate(I)]
def complete(g,s,targets0,M):
 x={e:z.Int('n'+e) for e in s}
 for k,q in list(targets0.items())+[('cycles',(0,)*5)]:
  # UNSAT means no arbitrarily high answer missing a listed divisor.
  # Test cycles independently by using strictly positive total degree.
  l=M[g,k]
  for m in l:
   assert all(e in s for e in m) and all(eqs(m,q))
   assert not any(u<=m for u in l if u!=m)
   if k!='cycles':assert not any(u<=m for u in M[g,'cycles'])
  verify('divisors',z.unsat,*[v>=0 for v in x.values()],*eqs(x,q),
        sum(x.values())>0 if k=='cycles' else True,
        *[z.Not(covers(x,m)) for m in l])
def general(T,F,h,s,control=False):
 # Integral up matching for any support. A directed closed cut certifies
 # absence of each proposed replacement, no primal graph search used.
 x={e:z.Bool('x'+e) for e in s}
 def poss(q,name):
  v={e:z.Int(name+e) for e in s}
  return z.And(*(eqs(v,q)+[z.If(x[e],t>=0,t==0) for e,t in v.items()]))
 def block(q,name):
  b={j:z.Int(name+'b'+j) for j in I}
  return z.And(*[z.Or(v==0,v==1) for v in b.values()],
   *[z.Implies(t,b[e[0]]>=b[e[1]]) for e,t in x.items()],
   sum(v*b[i] for v,i in zip(q,I))>0)
 def match(k):
  D={(i,j):poss(net(T[i]+T[j],h) if k=='u' else net(T[i]+F[j]+h),k+str(i)+str(j)) for i,j in it.product(A,repeat=2)}
  return z.Or(*(z.And(*(D[i,j] for i,j in enumerate(p))) for p in P))
 U=match('u');D=match('d')
 B=z.And(*(block(net(f,h),'f'+str(j)) for j,f in enumerate(F)))
 v={j:z.Bool('p'+j) for j in I}
 split=z.And(z.Or(*v.values()),z.Not(z.And(*v.values())),*[z.Implies(t,v[e[0]]==v[e[1]]) for e,t in x.items()])
 verify('positive',z.sat,U,D)
 verify('upBlocked',z.sat if control else z.unsat,U,B)
 verify('disconnected',z.sat if control else z.unsat,U,D,split)
 if control:verify('null',z.sat,U,D,B,split)
def main():
 M={(r['pattern'],r['query']):mons(r['primitiveMonomials']) for r in read('paths')}
 w=write('theorem','pattern repeated shared family requiredEntry primitiveGenerators maxShortestFactor rows scope')
 for r in read('patterns'):
  g=r['pattern']
  T,F,H,S,O=[r[y].split() for y in ('T','F','H','definite','formal')]
  h,=H
  s=S+O
  complete(g,s,dict(targets(T,F,h)),M)
  a=Counter(T).most_common()[0][0];assert T.count(a)>=2
  i=T.index(a)
  R=[m for j in A for m in M[g,'R'+str(j+1)]]
  U=M[g,'U'+str(i+1)*2]
  assert U
  factors=[min(sum(b.values()) for b in R if b<=u) for u in U]
  e=[(b,f) for f in F for b in h if sorted(a+b)==sorted(f)]
  allEdges=[a+b for a,b in it.permutations(I,2)]
  general(T,F,h,s)
  general(T,F,h,allEdges,g=='P01')
  if g=='P01':
   assert not e
   e=[('-','12')]
  else:assert e and a not in h
  w([g,a,*e[0],a+a,len(U),max(factors),r['rows'],'listed' if g=='P01' else 'all 20 arrows'])
  # Weighted adversary, on the listed graph.
  v={e:z.Real('c'+e) for e in s}
  def cost(m):return sum(v[k]*t for k,t in m.items())
  verify('weighted',z.unsat,*[t>=0 for t in v.values()],z.Or(*(z.And(*(cost(b)>cost(u) for b in R)) for u in U)))
 # Positive control for the one exceptional graph with arbitrary extra arrows.
 T,F,h=['2']*3,['12']*3,'34'
 S=('32','42','52')
 assert state(active({k:flows(S,q) for k,q in targets(T,F,h)},S))==(3,3,0,False)
 print('VERIFIED',sorted(checks.items()))
 print('synthetic counterexample 32 42 52 gives ranks 3 3 and no R or B')
if __name__=='__main__':main()
