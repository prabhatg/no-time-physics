"""First-order shape response of the seven Pfaffian basis functions on all 21 orbits."""
from axis import *
from lines import basis,as_poly,u as linesU,y as linesY
import json,csv
from flint import nmod_poly as poly,nmod_mat as mat
from itertools import permutations
def run(axis,p,writer):
 T=json.load(open('lines.json'))[axis+str(p)]
 F,Jac,Pf=[poly(T[t],p) for t in ('F','J','Pf')]
 V=[poly(T[x],p) for x in 'abcd']
 O=poly([],p);I=poly([1],p)
 def prod(seq):
  a=I
  for x in seq:a=a*x%F
  return a
 def ev(expr):
  return sum((int(t)*prod(pow(V[j],k,F) for j,k in enumerate(m)) for m,t in s.Poly(expr,*variables).terms()),O)
 def inv(g):
  gcd,h,_=g.xgcd(F);assert gcd==1
  return h%F
 def grad(g):return [ev(g.diff(x)) for x in variables]
 def det(M):
  return sum(((-1)**sum(i>j for k,i in enumerate(perm) for j in perm[k+1:])*prod(M[i][j] for i,j in enumerate(perm)) for perm in permutations(range(len(M)))),O)
 eq,f=chart(axis);assert ev(f)==Pf
 M=[grad(g) for g in eq]
 assert det(M)==Jac
 adj=[[(-1)**(i+j)*det([[M[k][l] for l in range(4) if l!=i] for k in range(4) if k!=j]) for j in range(4)] for i in range(4)]
 tang=[]
 for j in range(12):
  # shape(w) is linear. Axis.chart uses the fixed w list.
  import axis as src
  old=src.w
  try:
   src.w=[int(i==j) for i in range(12)]
   rhs=[-ev(r) for r in chart(axis)[0]]
  finally:src.w=old
  dot=lambda x,y:sum((u*v%F for u,v in zip(x,y)),O)
  t=[dot(row,rhs)*inv(Jac)%F for row in adj]
  assert [dot(row,t) for row in M]==rhs
  tang.append(t)
 for j in range(4):assert sum((w[i]*tang[i][j] for i in range(12)),O)==0
 gF=grad(f)
 def vec(g):return [int(g[i]) for i in range(189)]
 vals=[];der=[[] for i in range(12)]
 for orbit in basis(1,5):
  expr=as_poly(orbit).subs(dict(zip(linesU+linesY,(-a,-b,1,1,c,d))))
  r=ev(expr)*inv(Pf)%F
  vals.append(vec(r))
  gr=[(t-r*z)*inv(Pf)%F for t,z in zip(grad(expr),gF)]
  for i in range(12):der[i].append(vec(dot(gr,tang[i])))
 assert mat(vals,p).rank()==7
 active=vals.copy()
 ranks=[]
 for D in der:
  active+=D;ranks.append(mat(active,p).rank())
 assert ranks[:3]==[13,19,21] and ranks[-1]==21
 print(axis,p,'fixed 7, cumulative first-jet ranks',ranks)
 for i,row in enumerate(active):writer.writerow([axis,p,i,*row])
with open('jets.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 for axis in 'xy':
  for p in (10009,10039):run(axis,p,wr)
