"""Exploratory. Special smooth members, holomorphic symmetries of the split row 243."""
from koszul import *
import z3 as z
geo=G['7862.5'];L=geo['lines']
assert geo['Q']==[[2]]*4 and geo['X']==[[1,-2,3,-4,5,-6,7,-8],[2,1,4,3,6,5,8,7]]
assert geo['K']==[[1],[1]]
r=read('physical/descent')[0]
assert (r['row'],r['weak'],r['color'])==('243','01','00')
for e in ['12','21','51','35','45']:
 v=tuple(t[int(e[0])-1]-t[int(e[1])-1] for t in L)
 dims=[calc('7862.5',v,c,153)[0] for c in ['00','10','01','11']]
 assert dims==[2 if e in ('12','21') else 3]*4
 print('H1',e,v,dims)
perms=[p for p in it.permutations(range(4)) if sorted(zip(*L))==sorted(zip(*(L[i] for i in p)))]
assert perms==[(0,1,2,3)]
# commutator parity of one Pauli bit per factor
def good(b):return all(sum(x*y for x,y in zip(b,v))%2==0 for v in zip(*L))
bits=list(it.product(range(2),repeat=4));ok=[b for b in bits if good(b)]
assert ok==[(0,)*4,(1,)*4]
print('line-preserving factor permutations',len(perms),'centralizer tuples',len(ok)**2,'deck order',4)
Z=sp.diag(1,-1);X=sp.Matrix([[0,1],[1,0]]);J=sp.diag(1,sp.I)
def norm(a):
 for t in a:
  if t!=0:return a/t
assert norm(J*Z*J.inv())==Z and norm(J*X*J.inv())==norm(X*Z)
assert sum(all((a==0)==(b==0) for a,b in zip([0,1,1],vals)) for vals in it.permutations([0,1,1]))==2
counts=co.Counter()
for x,zs in it.product(bits,repeat=2):
 H=[X**a*Z**b*J for a,b in zip(x,zs)]
 sq=[norm(t*t) for t in H]
 assert all(t==(Z if a==0 else sp.eye(2)) for t,a in zip(sq,x))
 if not all(t==sq[0] for t in sq):
  counts['square rejected']+=1;continue
 # Global deck flip when necessary. The square test ensures uniform flips.
 H=[X**x[0]*t for t in H]
 assert all(t[0,1]==t[1,0]==0 for t in H)
 weights={sp.prod(t[j,j]**2 for t,j in zip(H,u)) for u in bits}
 assert weights=={-1,1}
 counts['vertex rejected']+=1
print('Wilson-compatible outer tuples',sum(counts.values()),sorted(counts.items()))
s=z.Solver();b=[z.Int('b'+str(i)) for i in range(4)]
s.add(*[z.Or(t==0,t==1) for t in b],*[sum(a*t for a,t in zip(col,b))%2==0 for col in zip(*L)])
s.add(z.Or(*[t!=b[0] for t in b]))
assert s.check()==z.unsat
s=z.Solver();u=z.Int('u');s.add(*[u==sum(t)%2 for t in bits]);assert s.check()==z.unsat
print('Z3 nonuniform centralizer UNSAT, common vertex parity UNSAT')
