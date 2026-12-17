"""Equivariant instanton monads. On boundary, evaluate their true paired line factors."""
from itertools import combinations as choose, combinations_with_replacement as cw, product
from axis import s,singular,fmt,shape,w
import csv,json
from flint import nmod_mat as mat,nmod_poly as pol
L=s.symbols('L:3')
Y=s.symbols('Y:3')
chars=[(1,0),(0,1),(1,1),(2,1)]
pairs=list(choose(range(4),2))
def matrix(r,d,z,p):
 return s.Matrix(3,3,lambda i,j:pow(z,int(r*i)%3,p) if (j-i-d)%3==0 else 0)
def check(p,wr):
 z=next(i for i in range(2,p) if pow(i,3,p)==1)
 T=[(matrix(i,j,z,p),matrix(-i,-j,z,p)) for i,j in chars]
 assert mat([[int(t)%p for t in a] for pair in T for a in pair],p).rank()==8
 code=[f'ring R={p},(a,b,c,d),dp;ideal I;']
 for i,j in product(range(3),repeat=2):
  x=list(s.symbols('a b'));x.insert(i,1);y=list(s.symbols('c d'));y.insert(j,1)
  P=sum(t*s.prod((x+y)[k] for k in m) for m,t in shape(w).items())
  forms=[[(s.Matrix(x).T*g*s.Matrix(y))[0] for g in pair] for pair in T]
  for k,l in pairs:
   code.append('I=std(ideal('+','.join(map(fmt,[P]+forms[k]+forms[l]))+'));if(I[1]==1){print(1);}else{print(0);}')
 out=list(map(int,singular('\n'.join(code))))
 assert len(out)==54
 checks=[sum(out[i::6]) for i in range(6)]
 print(p,'empty patches per pair',checks)
 data=json.load(open('lines.json'))
 def line(side):
  y=Y
  def W(pair):
   A,B=[(t if side=='x' else t.T)*s.Matrix(y) for t in pair]
   return s.Matrix(L).dot(A.cross(B))
  V=list(map(W,T))
  B=[]
  for i,j in pairs:
   a=s.Poly(s.expand(V[i]*V[j]),*(y+L))
   B.append([int(a.coeff_monomial(s.prod(y[k] for k in m)*s.prod(L[k] for k in n)))%p for m in cw(range(3),4) for n in cw(range(3),2)])
  return mat(B,p)
 X,Ym=line('x'),line('y')
 print(p,'Wronskian product spans',X.rank(),Ym.rank())
 def evaluate(side,H):
  t=data[side+str(p)]
  F,a,b,c,d,J,Pf=[pol(t[k],p) for k in ['F','a','b','c','d','J','Pf']]
  def powers(v,n):
   for m in cw(v,n):
    f=pol([1],p)
    for g in m:f=f*g%F
    yield f
  one=pol([1],p)
  terms=[m*n%F for m in powers([one,c,d],4) for n in powers([-a,-b,one],2)]
  V=[sum((int(H[i,j])*q for j,q in enumerate(terms)),pol([],p)) for i in range(6)]
  for i,h in enumerate(V):assert int((h*Pf*J.xgcd(F)[1]*F.derivative()%F)[188])==0
  return V,F
 vx,fx=evaluate('x',X);vy,fy=evaluate('y',Ym)
 R={tuple(map(int,r[:3])):list(map(int,r[3:])) for r in csv.reader(open('mixedtraces.csv'))}
 mats=[]
 for k in (1,2):
  U=mat([R[p,k,i] for i in range(90)],p)
  H=Ym*U*X.transpose()
  mats.append(H)
  print('power',k,'raw',[[int(H[i,j]) for j in range(6)] for i in range(6)])
 for tri in choose(range(4),3):
  indices=[pairs.index(h) for h in choose(tri,2)]
  valid=all(checks[i]==9 for i in indices)
  u=mat([[int(i in indices) for i in range(6)]],p)
  gx=sum((vx[i] for i in indices),pol([],p)).gcd(fx).degree()
  gy=sum((vy[i] for i in indices),pol([],p)).gcd(fy).degree()
  vals=[int((u*H*u.transpose())[0,0]) for H in mats]
  print('triple',tri,'surjective',valid,'hidden line zeros',gx,gy,'weighted response',vals)
  wr.writerow([p,*tri,int(valid),gx,gy,*vals])
with open('hidden.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow('p i j k surjective xzeros yzeros linear quadratic'.split())
 for p in (10009,10039):check(p,wr)
