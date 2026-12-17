"""Exact common Serre trace, dependence of jump planes, and both quartic tensors."""
from atlas import *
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
def main():
 T=dual4(special)
 polys=[prod(U(h),U(opp(h))) for h in directions]
 D=dm([quad(F) for F in polys])
 print('invariant quadratic basis rank',D.rank())
 assert D.rank()==4
 k=kernel(special)
 coeff=(dm([quad(k)])*D.inv()).to_list()[0]
 print('kernel quad',list(map(pair,quad(k))),'relation',list(map(pair,coeff)))
 assert all(coeff)
 M=dm([[mass(T,h,[int(i==j) for i in range(12)]) for j in range(12)] for h in directions])
 assert (dm([coeff])*M).is_zero_matrix and M.rank()==3
 for h,row in zip(directions,M.to_list()):
  assert [x/row[0] for x in row]==line(special,h)
 print('trace confirms all four hyperplanes and nonzero coefficients in the unique relation')
 # Test also the trivial block. Basis = C1*C2 with constant, C2^2 with U(00).
 unit={(0,)*6:one}
 R=[(1,unit),(2,U(O))]
 def trivial(w):
  return dm([[trace(T,i+j,prod(prod(u,v),polynomial(w))) for i,u in R] for j,v in R])
 assert trivial(shape).rank()==2
 C=dm([[trivial([int(i==j) for j in range(12)]).to_list()[r][s] for i in range(12)] for r,s in [(0,1),(1,1),(0,0)]])
 r1=dm(M.to_list()+C.to_list()[:2]).rank()
 r2=dm(M.to_list()+C.to_list()).rank()
 print('rank with trivial mixed and diagonal(11), then remaining diagonal',r1,r2)
 assert r1==3
 A=yuk(special,(2,0),(2,1))
 factors={}
 for h in chars[1:]:
  Q=covector(T,h)
  a=next(x for x in Q.values() if x)
  assert dual(special,h)==[{i:x/a for i,x in Q.items()}]
  factors[h]=a
 t=(2,1)
 mt=mass(T,t,shape)
 assert mt and mt==mass(T,opp(t),shape)
 scale=factors[t]*factors[opp(t)]/mt
 print('exchange scale in normalized quotient basis',pair(scale))
 with open('exchange.csv','w') as file:
  w=csv.writer(file,lineterminator='\n')
  w.writerow(['block','row','column','a','b','g','d'])
  for key,a,b in [('QQQL','QQ','QL'),('uude','ue','ud')]:
   B=dm(mixed(A[a],A[b])).scalarmul(scale)
   assert B.rank()==3
   print(key,'entry 00',pair(B.to_list()[0][0]))
   write(B,key,w)
if __name__=='__main__':main()
