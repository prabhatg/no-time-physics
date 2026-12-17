from flint import arb as A,ctx
from itertools import combinations_with_replacement as triples
ctx.prec=100
for t in (1,2,4):
 def density(n):
  f=[4*t*t*(A.pi()*j/n).sin()**2 for j in range(n)]
  return sum((1+f[i]+f[j]+f[k]).sqrt()*(1 if i==k else 3 if i==j or j==k else 6) for i,j,k in triples(range(n),3))/n**3
 v=density(48)
 for n in [3,4,5,6,8,12,16,24]:
  r=density(n)/v
  assert 0<r<1
  print(t,n,int((r*10**12).floor().unique_fmpz()))
