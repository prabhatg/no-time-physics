from pairing import *
import sympy as S
from collections import defaultdict
O=(0,0)
directions=[h for h in chars[1:] if h<opp(h)]
def dual4(v):
 # Invariant coinvariants of S^4 C(-3,-3)
 slots=[(i,e) for i in range(5) for e in reps(i+1,O)]
 I={s:j for j,s in enumerate(slots)}
 rows=[]
 for left,f,g in monad(v):
  for i in range(4):
   for m in mons(i+int(left),i+int(not left)):
    if weight(m):continue
    r=[0]*len(I)
    for j,p in enumerate((f,g)):
     for e,a in p.items():r[I[i+j,norm(add(e,m))]]+=a
    rows.append(r)
 D=S.Matrix(rows).to_DM().nullspace().to_Matrix()
 assert D.shape==(1,91)
 print('invariant trace',len(rows),'by',len(I),'rank',len(I)-1)
 return {s:K(int(c)) for s,c in zip(slots,D)}
def U(h):
 m,=reps(1,h)
 return {e:phase(-k*h[0]) for k,e in enumerate(orbit(m))}
def prod(A,B):
 D=defaultdict(lambda:zero)
 for u,x in A.items():
  for v,y in B.items():D[add(u,v)]+=x*y
 return {e:x for e,x in D.items() if x}
def trace(T,i,F):return sum((x*T[i,norm(e)] for e,x in F.items() if weight(e)==0),zero)
def quad(F):return [F.get(e,zero) for e in reps(2,O)]
def kernel(v):
 a,b=v[:2]
 r=defaultdict(lambda:zero)
 for left,f,g in monad(v):
  first=mono('x' if left else 'u')
  for e,c in g.items():
   for s in orbit(add(e,first)):r[s]+=K(c*(b if left else -a))
 return dict(r)
def covector(T,h):
 # U(-h) pairs with target R_h.
 return { (i,m):trace(T,i+2,prod({m:one},U(opp(h)))) for i,m in space(2,h)}
def mass(T,h,w):return trace(T,4,prod(prod(U(h),U(opp(h))),polynomial(w)))
from geometry import v as new,w
for v in [special,tuple(new)]:
 T=dual4(v)
 polys=[prod(U(h),U(opp(h))) for h in directions]
 D=dm([quad(F) for F in polys])
 coeff=(dm([quad(kernel(v))])*D.inv()).to_list()[0]
 print('input',v,'basis rank',D.rank(),'relation',list(map(pair,coeff)))
 M=dm([[mass(T,h,[int(i==j) for i in range(12)]) for j in range(12)] for h in directions])
 assert (dm([coeff])*M).is_zero_matrix
 print('trace rank',M.rank(),'rows 01 10 11 12, evaluation at chosen P',[pair(mass(T,h,w)) for h in directions])
 if v!=special:
  print('trace support',[(i,e,pair(x)) for (i,e),x in T.items() if x])
  print('rank on X',[(h,restriction(v,h,polynomial(w))) for h in directions])
  assert M.rank()==1 and not coeff[1]
