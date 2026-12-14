"""Certify an explicit degree-nine quotient map from all 189 chart lines to 21 labels."""
from flint import nmod_mat as mat,nmod_poly as poly
from itertools import product,combinations
import json
def run(axis,p,T):
 F,a,b,c,d,P=[poly(T[x],p) for x in ['F','a','b','c','d','Pf']]
 I=poly([1],p)
 U=[-a,-b,I];V=[I,c,d]
 def inv(z):
  g,u,v=z.xgcd(F)
  assert g==1
  return u%F
 def ev(z,w):
  return z.compose_mod(w,F)
 def label(u,v):return sum((r*pow(t,5,F)%F for r,t in zip(u,v)),I*0)
 D=label(U,V)
 R=P*inv(D)%F
 rows=[I]
 for j in range(21):rows.append(rows[-1]*R%F)
 def M(rows):return mat([[int(x[j]) for j in range(189)] for x in rows],p)
 assert M(rows[:-1]).rank()==21
 A,rank=M(rows).transpose().rref()
 assert rank==21
 G=poly([-int(A[j,21]) for j in range(21)]+[1],p)
 assert G.gcd(G.derivative())==1 and ev(G,R)==0
 z=next(k for k in range(2,p) if pow(k,3,p)==1)
 deck=[]
 for i,j in product(range(3),repeat=2):
  def act(v):return [v[(k+i)%3]*pow(z,j*k,p) for k in range(3)]
  u,v=act(U),act(V)
  t,h=inv(u[2]),inv(v[0])
  X=[-u[0]*t%F,-u[1]*t%F,v[1]*h%F,v[2]*h%F]
  g=sum((x*l for x,l in zip(X,T['l'])),I*0)
  assert ev(F,g)==0 and [ev(f,g) for f in [a,b,c,d]]==X
  assert ev(R,g)==R
  deck.append(g)
 assert all((g-h).gcd(F)==1 for g,h in combinations(deck,2))
 print(axis,p,'orbits',G.degree(),'monic label coefficients',list(map(int,G.coeffs())))
data=json.load(open('lines.json'))
for axis in 'xy':
 for p in (10009,10039):run(axis,p,data[axis+str(p)])
