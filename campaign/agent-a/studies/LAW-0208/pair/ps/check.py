import sympy as S
from itertools import product,permutations
from z3 import *
a,b,c,d=Reals('a b c d')
def prove(*h):
 s=SolverFor('QF_NRA');s.add(*h);assert s.check()==unsat
prove(a>0,a<1,b>0,b*b==1-a,(b*(1+a/2))**2>=1)
prove(a>0,a<1,b>0,b*b==1-a,b*(1+a/2)<=1-a)
prove(a>0,b>0,b<1,c>0,c<a/10,2*c>=2*a-b*a)
print('threshold and spin factors unsat')
x=S.symbols('x1:4',positive=True)
I=S.eye(4);z=I[:,3];h=[I[:,i] for i in range(3)]
G=I.copy()
for i,j,k in permutations(range(3)):
 G[i,j]=1-2*(1-x[k])/(x[i]*x[j])
def dot(a,b):return (a.T*G*b)[0]
def vec(a,b,c):return dot(a,b)*c+dot(b,c)*a-dot(a,c)*b
W=0
for bits in product([0,1],repeat=3):
 E=[(z,h[i])[t] for i,t in enumerate(bits)]
 C=[(h[i],-z)[t] for i,t in enumerate(bits)]
 V=S.zeros(4,1)
 for i,j,k in permutations(range(3)):
  V+=(vec(E[k],E[j],E[i])+vec(C[k],E[j],C[i]))/2
 W+=2*dot(V,V)/3
Y=sum((1-x[i])**2/(x[j]*x[k])**2 for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def same(a):
 assert S.cancel(a)==0,a
same((W-S.Rational(64,3)*Y).subs(x[2],2-x[0]-x[1]))
print('exact three-photon spin and polarization sum')
P=S.Matrix([[0,1],[1,0]]);R=S.Matrix([[0,-S.I],[S.I,0]]);T=S.diag(1,-1)
singlet=0
for a,b in product([P,R],repeat=2):
 M=b*T*a-a*T*b
 assert M==M.trace()*S.eye(2)/2
 singlet+=S.simplify(S.Abs(M.trace())**2/2)
assert singlet==16
print('exact two-photon spin and polarization sum')
a,y=S.symbols('a y',positive=True)
F=a**2/(1+a)**2*(1/(1+a-y)-1/y+2/(1+a)*S.log(y/(1+a-y)))
same(S.diff(F,y)-a**2/y**2/(1+a-y)**2)
J=2*a*(1-a)/(1+a)**2-4*a**2*S.log(a)/(1+a)**3
same(S.expand_log(F.subs(y,1)-F.subs(y,a),force=True)-J)
# Integrate J using -log(a)/(1+a)
r=1+a
H=-2*a+2/r+(6-8/r+2/r**2)*S.log(a)
same(S.diff(H,a)-4*S.log(a)/r-J)
print('exact Dalitz primitives')
v,k=S.symbols('v k',positive=True)
t=k/(1-v*v)
L=v**3/3+(k-2)*v+2*S.atanh(v)-k*v/(1-v*v)
same(S.diff(L,v)-(1-t)*(1+k/(2*t))*v/t*S.diff(t,v))
print('exact internal conversion primitive')
