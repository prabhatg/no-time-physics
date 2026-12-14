"""Independent derivative test with chart-fixed exact polynomials and Hensel lift."""
from geometry import w,v
from bench import shape,monad
import sympy as s,csv
from itertools import combinations
from math import prod
p=13
pts=[list(map(int,row[1:])) for row in list(csv.reader(open('curves.csv')))[1:] if row[0]=='13']
u,t=s.symbols('u t')
cols=[i for i in range(2,14) if i not in (5,8)]
assert (v[0],v[1],v[5],v[8])==(1,1,1,0) and len(cols)==10
def Q(r):return [r[i]*u**2+r[i+3]*u*t+r[i+6]*t**2 for i in range(2,5)]+[u,t,r[0]*u+r[1]*t]
def ev(P,Z):return sum(c*prod(Z[j] for j in k) for k,c in P.items())
def vec(f,n):
 g=s.Poly(f,u,t)
 return [g.coeff_monomial(u**(n-k)*t**k) for k in range(n+1)]
def matrix(b,Z):
 return s.Matrix([vec(q*ev(F,Z),2)+vec(q*ev(G,Z),5) for i,(F,G) in enumerate(monad(b)) for q in ([u,t] if i<3 else [1])])
def point(row):
 r=row[:11];z=Q(r);assert r[2]==1
 P=shape(w)
 R=s.Matrix(vec(ev(P,z),9))
 assert R%p==s.zeros(10,1)
 var=[5,8,3,6,9,4,7,10,0,1]
 grad=[]
 for i in var:
  Z=Q([int(i==k) for k in range(11)])
  Z[-3:-1]=[0,0]
  df=sum(c*sum(Z[j]*prod(z[k] for k in m[:l]+m[l+1:]) for l,j in enumerate(m)) for m,c in P.items())
  grad.append(vec(df,9))
 J=s.Matrix(grad)
 assert J.det()%p==row[11]
 corr=-(J.T.inv_mod(p)*(R/p))%p
 for i,h in zip(var,corr):r[i]+=h*p
 Z=Q(r)
 assert all(k%p**2==0 for k in vec(ev(P,Z),9))
 M=matrix(v,Z);f=M.det()
 assert f%p==row[12]
 B=M.adjugate()
 G=[int((B*matrix([int(k==i) for k in range(14)],Z)).trace()%p**2) for i in cols]
 assert sum(G[:3])%p==row[13] and G[1]%p==row[14]
 print('lift',r,'jac mod p',row[11],'visible det',int(f%p**2),'gradient',G)
 return G
g=[point(row) for row in [pts[0],pts[-1]]]
A=[0,0,-167660775508,-770160537941,337030739589,531636534787,-820684425347,427300294100,258490576338,10570906841,331742686681,-249455105017,198937807386,274893025882]
M=s.Matrix(g+[[int(i==2) for i in cols],[A[i] for i in cols]])%p
print('restricted columns',cols,'four rows',M)
for js in combinations(range(10),4):
 minor=M[:,list(js)]
 if minor.det()%p:
  print('minor',js,minor,'det',minor.det(),'residue',minor.det()%p);break
else:raise ValueError('not transverse')
print('slice determinant',s.Matrix([[sum(row[:3]),row[1]] for row in g]).det()%p)
