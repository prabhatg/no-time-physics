"""Test the all-Higgs cofactor implication and weaker hypotheses."""
from scan import *
import z3 as z
from math import prod
import sympy as sp
def verify():
 total=0;good=0;dressed=Counter()
 seen=set()
 for r in csv.DictReader(open('charges.csv')):
  if not r['T']:continue
  T,F,H,S,O,p=[tuple(r[k].split()) for k in ('T','F','H','S','uncertain','preferred')]
  for extra in subsets(O):
   s=tuple(sorted(S+extra))
   f=score(T,F,H,s,p)
   if r['row']!='TQ' and len(extra)==len(O) and f[1]=='PASS':dressed[(f[7],f[8])]+=1
   key=T,F,H,s
   if key in seen:continue
   seen.add(key)
   for u,d in product(H,H):
    # Delete row u and column d. A cofactor monomial uses all other rows and columns.
    A,B=list(H),list(H);A.remove(u);B.remove(d)
    co=min(sum(cost(s,net(j,i)) for i,j in zip(A,bb)) for bb in permutations(B))
    assert min(INF,co)==cost(s,net(u,d))
    if co>=INF:continue
    for a,b,c in product(T,T,T):
     du=cost(s,net(a+b,u))
     if du==INF:continue
     for e in F:
      dd=cost(s,net(c+e+d))
      if dd==INF:continue
      total+=1
      assert cost(s,net(a+b+c+e))<=du+dd+co
   good+=int(bool(f[12]!='-'))
 print('VERIFIED cofactor dressings',total,'charge graphs with matter',len(seen),'common full rank',good)
 print('bare-b survivors with all listed S by minimum (TFF,TTTF)',sorted(dressed.items()))
 # All preorders through three pairs. The symbolic allowed entries are independent.
 # A rank n-1 map has only one singular diagonal SCC. Exhaust reachability and adjugate support.
 for n in [1,2,3]:
  A=range(n);count=0
  for edges in subsets(tuple(permutations(A,2))):
   E=set(edges)|{(i,i) for i in A}
   if any((i,j) in E and (j,k) in E and (i,k) not in E for i,j,k in product(A,repeat=3)):continue
   count+=1
   M=sp.Matrix(n,n,lambda i,j:sp.Symbol(f'm{i}{j}') if (j,i) in E else 0)
   for u,d in product(A,A):
    assert (M.cofactor(u,d)!=0)==((u,d) in E)
  print('VERIFIED preorders, all symbolic cofactors',n,count)
 # Z3 charge addition, any number of slots by coordinate. c is the charge
 # left after subtracting 1 from a down-type operator in the selected slot.
 a,b,u,d,x,y,m=z.Ints('a b u d x y m')
 z1=z.Solver()
 z1.add(a-u+x==0,b+d+y==0,u-d+m==0,a+b+x+y+m!=0)
 assert z1.check()==z.unsat
 print('VERIFIED Z3 cofactor mismatch',z1.check())
 for n in range(1,4):
  # Test h^2 (h-1)! triangle bound on a normalized monomial envelope.
  from math import factorial
  N=n*n*factorial(n-1)
  q=z.Real('q');t=z.Reals(' '.join('x'+str(i) for i in range(N)))
  s=z.Solver();s.add(q>=0,*(v<=q for v in t),sum(t)>N*q)
  assert s.check()==z.unsat
  print('VERIFIED Z3 triangle violation',n,N,s.check())
 # Counterexample against any direct lower bound on an actual Wilson coefficient.
 w=z.Real('wilson')
 s=z.Solver();s.add(q==1,w==0)
 assert s.check()==z.sat
 print('VERIFIED Z3 permitted order-one charge weight with vanishing Wilson coefficient',s.check())
if __name__=='__main__':verify()
