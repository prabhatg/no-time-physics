"""Exact incidence, analytic rank strata and independent standard bases."""
import sympy as s
from itertools import product,combinations
from ast import literal_eval
from flint import nmod_mat
import subprocess,os
import z3
P=dict(literal_eval(next(x.split('nonzero ')[1] for x in open('input.log') if x.startswith('shape sharp nonzero '))))
C=s.Matrix(4,4,lambda i,j:P[str(j//2*2)+str(j%2*2)+str(i//2*2)+str(i%2*2)])
print('corner',C,'det',C.det())
def mat(tag):return s.Matrix(2,2,s.symbols(tag+'0:4'))
X,Y,U,V,A,H=map(mat,'xyuvah')
Z=X.T.row_join(-V.T)
W=U.col_join(Y)
B=H.T
res=Z*W
pot=s.trace(B*res)
g=list(res)+list(W*B)+list(B*Z)
vars=list(Z)+list(W)+list(B)
vars=[v for u in vars for v in u.free_symbols]
assert len(set(vars))==len(vars)==20
assert all(s.expand(s.diff(pot,t)-v)==0 or s.expand(s.diff(pot,t)+v)==0
 for t,v in zip(list(H)+list(X)+list(V)+list(U)+list(Y),
 list(res)+list((W*B)[:2,:])+list((W*B)[2:,:])+list((B*Z)[:,:2].T)+list((B*Z)[:,2:].T)))
print('W3',pot.expand())
print('variables',len(vars),'gradient',len(g))
# Holomorphy of both negative pairs, Schur complement of the plus sector.
blocks={(1,2):A,(1,3):U,(2,3):V,(0,2):-X.T*A,(0,1):-Y.T*A,(0,3):-X.T*U}
vec=lambda m:s.Matrix(list(m))
v=C.inv()*vec(blocks[0,1])
F=P.copy()
F['1111']=(vec(V).T*v)[0]
for (a,b),matr in blocks.items():
 for i,j in product(range(2),repeat=2):
  q=iter([2*i,2*j])
  F[''.join(str(1 if k in (a,b) else next(q)) for k in range(4))]=matr[i,j]
for i,K in [(1,X),(2,Y)]:
 j,k=[u for u in (1,2,3) if u!=i]
 D=s.zeros(9)
 for m,c in F.items():D[3*int(m[j])+int(m[k]),3*int(m[0])+int(m[i])]=c
 E=s.zeros(9,2)
 for b in range(2):
  E[3+2*b,b]=1
  for a in range(2):E[6*a+1,b]=K[a,b]
 O=D*E
 print('negative graph residual',i, O.T)
 if i==1:
  assert O==s.zeros(9,2)
  h=s.eye(9)[:,4]
  for l,r in enumerate([0,2,6,8]):h[r]=-v[l]
  assert (D*h).applyfunc(s.expand)==s.zeros(9,1)
 else:
  assert O[[1,7],:]==-res
  assert O[[0,2,3,4,5,6,8],:]==s.zeros(7,2)
# independent flip characters encoded by bit masks
volume=15
free=[0,6,10,12,3,5] # corner and even motions, upper bundle gradients
rev=6 # (03) partner, complement under CY volume
assert all((rev^rev^j)!=volume for j in free+[rev])
print('reverse with two or three factors forbidden',free,rev)
for r in range(3):
 n=2-r
 for j in range(n+1):
  # B rank r, image(W) dimension j, after reducing source and target to n.
  m=r*(4-r)+j*(4+n-j)+n*(4-j)
  print('rank B,W',r,j,'active',m,'total',m+24)
  assert m<=12
# independent rational and good reduction checks
for p in (0,10009,10039):
 ring='ring R='+str(p)+',('+','.join(map(str,vars))+'),dp;'
 script=ring+'\noption(redSB);\n'
 for name,eq in [('inc',list(res)),('crit',g)]:
  script+='ideal '+name+'='+','.join(str(t).replace('**','^') for t in eq)+';\n'
  script+='ideal G'+name+'=std('+name+');print(dim(G'+name+'));print(size(G'+name+'));print(mult(G'+name+'));\n'
 script+='quit;\n'
 q=subprocess.run([os.getenv('SINGULAR','Singular'),'-q'],input=script,text=True,capture_output=True,check=True)
 out=[int(t.strip()) for t in q.stdout.splitlines() if t.strip() and not t.startswith('//')]
 assert not q.stderr and len(out)==6 and out[0]==16 and out[3]==12
 print('Singular',p,'dim GBsize mult (inc incl B, crit)',out)
 if p==0:base=out
 else:
  assert out==base
  assert nmod_mat([list(map(int,row)) for row in C.tolist()],p).rank()==4
def test(msg,expect,*args):
 sol=z3.Solver();sol.add(*args);ans=sol.check()
 print(msg,ans);assert ans==expect
r,j=z3.Ints('r j');n=2-r
size=r*(4-r)+j*(4+n-j)+n*(4-j)
tests=[r>=0,r<=2,j>=0,j<=n]
test('upper',z3.unsat,*tests,size>12)
test('regular',z3.sat,*tests,size==12,r==0,j==2)
test('forced rank',z3.unsat,*tests,size==12,r+j!=2)
test('reverse cut',z3.unsat,*tests,r>=1,size>=11)
