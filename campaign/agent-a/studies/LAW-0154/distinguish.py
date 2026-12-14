"""Challenge: are the two tests the same labelled equations in different coordinates?"""
from smooth import simplify,seeds,product,L
from itertools import permutations
assert [p for p in permutations(range(5)) if sorted(tuple(x[i] for i in p) for x in L)==sorted(L)]==[tuple(range(5))]
def ratios(seed):
 a,b,Y=simplify(seed)
 R=[]
 for i,j in product([0,1],repeat=2):
  d={t:int(u==v) for u,pair in zip([i,j],Y) for v,t in enumerate(pair)}
  f,g=a.subs(d),b.subs(d)
  u,v=Y[-1]
  det=(f.coeff(u)*g.coeff(v)-f.coeff(v)*g.coeff(u)).expand()
  m=[det.coeff(x,2).coeff(w,2) for x,w in product(Y[2],Y[3])]
  assert all(m)
  R.append(m[0]*m[3]/m[1]/m[2])
 print(seed,R)
 return sorted(min(r,1/r) for r in R)
assert ratios(seeds[0])!=ratios(seeds[1])
print('VERIFIED distinct under deck-compatible ambient coordinate changes preserving split labels')
