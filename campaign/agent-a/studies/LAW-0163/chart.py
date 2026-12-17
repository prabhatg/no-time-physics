from ast import literal_eval
from itertools import product
from flint import nmod_mat
import sympy as s
P=dict(literal_eval(next(x.split('nonzero ')[1] for x in open('input.log') if x.startswith('shape sharp nonzero '))))
def certified(A):
 r=A.rank()
 for p in (10009,10039):
  assert nmod_mat([[int(x.p)*pow(int(x.q),-1,p)%p for x in a] for a in A.tolist()],p).rank()==r
 return r
G=s.Matrix([[P[m]]+[(1-int(i))*P[m] for i in m] for m in P])
assert certified(G)==5
corners=[(m,v) for j,(m,v) in enumerate(P.items()) if j not in G.T.rref()[1]]
free=s.symbols('c0:11')
D=P.copy()
D.update({m:v for (m,_),v in zip(corners,free)})
Z=s.symbols('z')
def mat(t):return s.Matrix(2,2,s.symbols(t+'0:4'))
A,U,V,Q,R,S=map(mat,'auvqrs')
# 01,02,03 are Q,R,S. Gauge-fix projective extension vectors individually.
for (i,j),M in zip([(1,2),(1,3),(2,3),(0,1),(0,2),(0,3)],[A,U,V,Q,R,S]):
 for a,b in product(range(2),repeat=2):
  h=iter([a*2,b*2])
  D[''.join('1' if k in (i,j) else str(next(h)) for k in range(4))]=M[a,b]
D['1111']=Z
C=s.Matrix(4,4,lambda i,j:P['%d%d%d%d'%(j//2*2,j%2*2,i//2*2,i%2*2)])
l=s.symbols('l0:4')
X,Y=map(mat,'xy')
plus=s.Matrix(s.symbols('p0:4'))
vars=list(free)+list(A)+list(U)+list(V)+list(Q)+list(R)+list(S)+[Z]+list(l)+list(X)+list(Y)+list(plus)
assert len(vars)==52
eq=[]
for i,T in [(1,X),(2,Y)]:
 M=s.zeros(9)
 j,k=[a for a in (1,2,3) if a!=i]
 for m,c in D.items():M[3*int(m[j])+int(m[k]),3*int(m[0])+int(m[i])]=c
 for a in [0,1]:
  e=s.eye(9)[:,3+2*a]+l[2*i-2+a]*s.eye(9)[:,5-2*a]
  for b in [0,1]:e[6*b+1]=T[b,a]
  eq+=list((M*e)[[1,3,5,7],:])
 if i==1:
  e=s.eye(9)[:,4]
  for j,w in enumerate([0,2,6,8]):e[w]=plus[j]
  eq+=list((M*e)[[0,2,4,6,8],:])
J=s.Matrix(eq).jacobian(vars)
for t in (0,1,2):
 d=dict(zip(vars,[0]*len(vars)))
 d.update(dict(zip(free,[v for m,v in corners])))
 for B in (U,V,A,X,Y):d.update(dict(zip(B,list(t*s.eye(2)))))
 for B in (Q,R,S):d.update(dict(zip(B,list(-t*t*s.eye(2)))))
 b=C.inv()*s.Matrix(list(t*t*s.eye(2)))
 d.update(dict(zip(plus,b)))
 d[Z]=-t*(b[0]+b[3])
 assert s.Matrix(eq).xreplace(d)==s.zeros(21,1)
 r=certified(J.xreplace(d))
 assert r==(17 if t==0 else 21)
 print('t',t,'shape+bundle chart variables',len(vars),'Jacobian rank',r,'tangent',len(vars)-r)
print('regular chart',52-21,'including four freely chosen e line angles')
