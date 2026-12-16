from flint import arb as A,ctx
from cost import sums,prop,lo
from itertools import combinations_with_replacement
ctx.prec=212
h=A(1)/2**60
for W in [8,16,32]:
 a=2*A.pi()/W
 d=[(2/a*(a*i/2).sin())**2 for i in range(W)]
 def mode(i):return 1 if i in [0,W//2] else 2
 def branch(P):
  lines=[]
  for j,k in combinations_with_replacement(range(1+W//2),2):
   b=1+d[j]+d[k];m=(1+(j!=k))*mode(j)*mode(k)
   poles=[prop(h,(b+t).sqrt()) for t in d]
   for i,(t,g) in enumerate(poles):
    u,w=poles[(i+P)%W]
    lines.append((t+u,g*w*m/h))
  def B(E):
   return sum(c*sums(t,h*E)[0] for t,c in lines)
  return B
 rest=branch(0)
 for P in (1,2):
  moving=branch(P)
  for m in (1500,1990):
   E=A(m)/1000
   val=rest(E)
   # A mobile free-pair control only asks if it clears the upper collapse bracket.
   r=(val-moving(E+A(1)/1000))/val
   assert r>0
   print(W,P,m,lo(val),lo(r))
