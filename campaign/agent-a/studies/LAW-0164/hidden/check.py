"""Independent root, charged cohomology and interval checks. All arithmetic exact."""
from itertools import combinations,product
from fractions import Fraction as F
import sympy as s
from collections import Counter

x,y=s.symbols('x y')
D=x+y
def c2(plus,minus):
 assert sum(plus)-sum(minus)==0
 return s.expand((sum(t*t for t in minus)-sum(t*t for t in plus))/2)
tx=c2([x,y]*3,[3*D])
vis=c2([x,y]*3,[D,2*D])
hid=c2([s.Integer(0)]*6,[D,D,-D,-D])
def dual(q):return tuple(s.expand(3*D*q*j).coeff(x,2).coeff(y,2) for j in [x,y])
print('TX,V,U',[(q,dual(q)) for q in [tx,vis,hid]])
assert s.expand(vis+hid-tx)==0
assert dual(vis-hid)==(0,0) and vis!=hid
# character multiplicities of the cokernel on X
trip=[(1,0),(0,1),(1,1)]
cols=[((sign*r)%3,(sign*d)%3) for r,d in trip for sign in [1,-1]]
C=Counter({k:2 for k in product(range(3),repeat=2)})
C.subtract(cols)
print('H1(U) multiplicities',sorted(C.items()))
assert sum(C.values())==12 and C[0,0]==2
def rankp(M,p):
 a=[list(row) for row in M];h=0
 for c in range(len(a[0])):
  i=next((i for i in range(h,len(a)) if a[i][c]%p),None)
  if i is None:continue
  a[h],a[i]=a[i],a[h]
  den=pow(a[h][c],-1,p)
  for i in range(h+1,len(a)):
   v=den*a[i][c]%p
   if v:a[i]=[(a0-v*a1)%p for a0,a1 in zip(a[i],a[h])]
  h+=1
 return h
primes=(10009,10039)
for p in primes:
 z=next(z for z in range(2,p) if z**3%p==1)
 def col(r,d,v):
  return [v[k]*pow(z,r*i,p)*(int((i+d)%3==j)) for k,i,j in product(range(2),range(3),range(3))]
 B=[col(r,d,((1,0),(0,1),(1,1))[n//2]) for n,(r,d) in enumerate(cols)]
 I=[col(0,0,v) for v in ((1,0),(0,1))]
 assert (rankp(B,p),rankp(B+I,p))==(6,8)
 print('prime, omega, ranks',p,z,6,8)
# E8 roots scaled by two. SU(2) structure root e7+e8.
def rt(i,j,a=1,b=-1):return tuple(2*(a*(n==i)+b*(n==j)) for n in range(8))
E=[rt(i,j,a,b) for i,j in combinations(range(8),2) for a,b in product([-1,1],repeat=2)]
E+=[v for v in product((-1,1),repeat=8) if sum(v)%4==0]
def dot(x,y):
 n=sum(a*b for a,b in zip(x,y));assert n%4==0
 return n//4
u=rt(6,7,1,1);w=rt(0,1)
roots=[r for r in E if dot(r,u)==0]
W=[r for r in E if dot(r,u)==1]
D4=[r for r in roots if not any(r[4:])]
def T(R):return F(sum(dot(r,w)**2 for r in R),4)
print('E8 E7 56 D4 root or weight counts and trace indices',[(len(R),str(T(R))) for R in [E,roots,W,D4]])
assert [len(R) for R in [E,roots,W,D4]]==[240,126,56,24]
assert [T(R) for R in [E,roots,W,D4]]==[30,18,6,6]
assert sum(dot(r,u)**2 for r in E)==4*30
print('b E7(two), E7(pure), D4(pure)',3*T(roots)-2*T(W),3*T(roots),3*T(D4))
# Bimultiplicative Chevalley cocycle via integral simple-root coordinates
S=[(1,-1,-1,-1,-1,-1,-1,1),rt(0,1,1,1)]+[rt(i+1,i) for i in range(6)]
R=s.Matrix(S).T.inv()
co={r:tuple(R*s.Matrix(r)) for r in E}
assert all(t.is_Integer for a in co.values() for t in a)
def eps(r,k):
 a,b=co[r],co[k]
 return (-1)**(int(sum(a[i]*b[j]*(1 if i==j else dot(S[i],S[j])) for i in range(8) for j in range(i+1)))%2)
def op(r,q):
 out=Counter()
 for k,v in q.items():
  if dot(r,k)==-1 and v:
   t=tuple(a+b for a,b in zip(r,k))
   assert t in W
   out[t]=v*eps(r,k)
 return out
# Cache the complete E7 action and check all non-Cartan commutators on the 56.
act={r:{v:next(iter(op(r,{v:1}).items())) for v in W if dot(r,v)==-1} for r in roots}
def comp(r,s,v):
 if v not in act[s]:return 0
 k,a=act[s][v]
 return a*act[r].get(k,(None,0))[1]
for r,k in combinations(roots,2):
 d=dot(r,k)
 if d==-1:
  sign=eps(r,k)
  step=act[tuple(a+b for a,b in zip(r,k))]
 for v in W:
  lhs=comp(r,k,v)-comp(k,r,v)
  rhs=(sign*step.get(v,(None,0))[1] if d==-1 else -dot(r,v) if d==-2 else 0)
  assert lhs==rhs
print('step pairs on all weights',len(roots)*(len(roots)-1)//2,len(W))
# Opposite weights in E7 have equal norm. Relative sign E_{-r}=-E_r^t.
def neg(r):return tuple(-a for a in r)
def rotate(q,r,n):
 out=Counter(q)
 out.update({k:n*v for k,v in op(r,q).items()})
 out.update({k:n*v for k,v in op(neg(r),q).items()})
 return out
def moments(q):
 assert all(sum(q[k]*v for k,v in op(r,q).items())==0 for r in roots)
 assert all(sum((2*k[i]-u[i])*v*v for k,v in q.items())==0 for i in range(8))
def matrix(q,t):
 A=[]
 for r in roots:
  v=[op(r,Q) for Q in (q,t)]
  if r in D4:assert all(not j for j in v)
  A.append([z[k] for z in v for k in W])
 for h in [rt(i,j) for i,j in zip(range(5),range(1,6))]+[rt(0,1,1,1),rt(6,7)]:
  A.append([dot(h,k)*Q[k] for Q in (q,t) for k in W])
 return A
q=Counter({rt(4,6,1,1):1,rt(4,7,-1,1):1})
t=q
for n,r in zip([2,3,5],[rt(4,5),rt(4,5,1,1),rt(6,7)]):
 t=rotate(t,r,n)
moments(q);moments(t)
print('two D-flat witnesses in grade 1',sorted(q.items()),sorted(t.items()))
a=matrix(q,t);c=matrix(q,q)
for p in primes:print('D4 orbit rank and aligned control',p,rankp(a,p),rankp(c,p))
assert s.polys.matrices.DomainMatrix.from_list_sympy(133,112,a).rank()==105
assert s.polys.matrices.DomainMatrix.from_list_sympy(133,112,c).rank()==55
for p in primes:
 assert (rankp(a,p),rankp(c,p))==(105,55)
print('rank over Q',105,55)
def atan(k):
 v=sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(30))
 return [v,v+F(1,61*k**61)]
a1,a2=atan(5);b1,b2=atan(239)
piL,piH=16*a1-4*b2,16*a2-4*b1
def lnsmall(z):
 t=F(z-1,z+1)
 assert 0<t<=F(1,3)
 v=sum(2*t**i/i for i in range(1,100,2))
 return v,v+2*t**101/(101*(1-t*t))
ll,lh=lnsmall(2)
vl,vh=lnsmall(F(5,4))
nl,nh=3*ll+vl,3*lh+vh # ln(10)
def enclose(l,h):
 assert l<h
 u=10**9
 return str(l*u//1)+'..'+str(-((-h*u)//1))+' times 1e-9'
# M=2*10^25, rho=2.5*10^-11 = 10^-10 /4
for b in [42,18,54]:
 lo=25+(ll-50*piH/b)/nl
 hi=25+(lh-50*piL/b)/nh
 # numerator is negative, so upper uses larger denominator
 assert lh-50*piL/b<0
 print('b',b,'log10 scale/eV',enclose(lo,hi))
 print('log10 ratio fourth power/rho',enclose(4*lo+10+2*ll/nh,4*hi+10+2*lh/nl))
 print('required inverse coupling',enclose(b*(55*nl+3*ll)/(4*piH),b*(55*nh+3*lh)/(4*piL)))
 assert lo>18
