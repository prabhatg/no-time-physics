"""Independent binary tensor evaluator. Bases use exponents of the second coordinate."""
from itertools import product
from hashlib import sha256
from sympy import Matrix
def box(*shape):return list(product(*(range(i+1) for i in shape)))
def dual(p):return tuple(2-i for i in p)
mons=[p for p in box(2,2,2,2) if sum(p)%2==0 and p<=dual(p)]
def equation(seed,fn=lambda p: True):
 return {q:v for i,p in enumerate(mons) if fn(p)
     for v in [1+int(sha256(f'{seed} {i}'.encode()).hexdigest(),16)%61] for q in (p,dual(p))}
def orbit(deg,chi):
 # both source and target have two negative factors
 for a in box(*deg):
  b=tuple(n-i for n,i in zip(deg,a))
  if a<b and sum(a)%2==0:yield {a:1,b:chi}
S=list(orbit((2,4,1,1),1))
R=[min(a) for a in orbit((0,2,3,3),1)]
F=list(orbit((1,3),-1))
def vector(p,s):
 m={}
 for (i,j,k,l),c in s.items():
  for (t,x,y,z),d in p.items():
   if t==i and 0<=j-x<=2:
    a=(0,j-x,k+y,l+z)
    m[a]=m.get(a,0)+c*d
 return [m.get(a,0) for a in R]
def linear(p,s,f,endpoint):
 # y residual P*F has y1 exponent -1-i+y. Pick 0 on chart 0, -1 on chart 1.
 return (1 if endpoint else -1)*sum(
  c*d*p.get((a,b-1,1+i-k,j-l),0)
  for (a,b,k,l),c in s.items() if k==endpoint
  for (i,j),d in f.items())
def mats(p):
 M=Matrix([vector(p,s) for s in S]).T
 B=[Matrix([[linear(p,s,f,i) for s in S] for f in F]) for i in (0,1)]
 return M,B
def probe(p,show=False):
 M,B=mats(p);N=Matrix.hstack(*M.nullspace());Q=B[0]*N
 assert Q==B[1]*N
 if show:
  print('P',*[p.get(v,0) for v in mons])
  print('M, [M;B] ranks',M.rank(),M.col_join(B[0]).rank())
  print('mix rank',Q.rank(),'kernel dimension',len(Q.nullspace()))
  print('pivot-free S coordinates',*[min(S[i]) for i in range(15) if i not in M.rref()[1]])
  print('mix',Q.tolist())
  for w in Q.nullspace():
   v=N*w
   z=v.to_DM().clear_denoms(convert=True)[1].to_Matrix()
   assert M*z==Matrix.zeros(12,1) and all(A*z==Matrix.zeros(2,1) for A in B)
   print('ker primitive',list(z))
 return M.rank(),Q.rank()
def up():
 out=[]
 for sign in [1,-1]:
  # Q2 against u4, then u2 against Q4
  A=list(orbit((1,3),-sign))
  X={(0,1):1,(1,0):-sign}
  out.append([sum(c*X.get((t,x-1),0) for (t,x),c in t2.items()) for t2 in A])
 print('U24,U42 up to block sign',out)
 assert all(any(x) for x in out)
if __name__=='__main__':
 print('orbit indices',mons)
 print('S indices',[min(s) for s in S])
 print('F indices',[min(f) for f in F])
 up();assert probe(equation(9331),True)==(12,2)
def special():
 yield 'general',equation(9331),2
 yield 'tx',equation(9331,lambda p:(p[0]+p[1])%2==0),1
 yield 'y',equation(9331,lambda p:p[2]%2==0),0
