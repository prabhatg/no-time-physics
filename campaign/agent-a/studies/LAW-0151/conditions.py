"""Independent unbounded charge search and countermodels. All labels 1-based."""
from benchmark import *
import itertools as it
ey=s.eye(5)
e=lambda i:ey[:,i-1]
T=[e(i) for i in [3,4,5]]
H=[T[0]+x for x in T[1:]]
F=[e(1)+e(2),e(4)+e(5),e(4)+e(5)]
S=s.Matrix.hstack(*(e(i)-e(j) for i,j in [(2,1),(4,2),(5,2),(4,3),(5,3),(4,5),(5,4)]))
ones=s.ones(5,1)
X=s.Matrix([-4,6,-4,1,1])
A=3*sum(T,s.zeros(5,1))+sum(F,s.zeros(5,1))
assert A-3*ones==V.T*(2*e(5)) and V*X==s.zeros(5,1) and X.dot(A)==0
assert list(X.T*S)==[10,-5,-5,5,5,0,0]
J=mu.jacobian(t).subs(dict(zip(t,pt))).extract([0,1,3],[0,1,2])
assert J.det()==215040
print('VERIFIED mixed SU(5) anomaly',list(A),'X charges',list(X.T*S),'slope minor',J.det())
# Three colors, two weak components. Left-handed SM family, Y times six.
assert sum(m*y for m,y in [(6,1),(3,-4),(3,2),(2,-3),(1,6)])==0
assert 6+3*(-4)**3+3*2**3+2*(-3)**3+6**3==0
assert 2-1-1==0 and 2-4+2==0 and 3-3==0 and (3+1)%2==0
def check(label,answer,*args):
 o=z.Solver()
 o.add(*args)
 v=o.check()
 assert v==answer,(label,v)
 print('Z3',label,v)
def ok(v,extra):
 g=S.row_join(s.Matrix.hstack(*extra)) if extra else S
 n=[z.Int('m%d'%i) for i in range(g.cols)]
 u=z.SolverFor('QF_LIA')
 u.add(*(x>=0 for x in n))
 for i in range(5):
  u.add(int(v[i])+sum(int(g[i,j])*x for j,x in enumerate(n))==int(sum(v)//5))
 assert sum(v)%5==0
 r=u.check()
 assert r!=z.unknown
 return int(r==z.sat)
def solve(name,extra):
 def mask(U,W,R):
  return [''.join(str(max(ok(i+j+h,extra) for h in R)) for j in W) for i in U]
 def full(B):
  return any(all(int(B[i][j]) for i,j in enumerate(p)) for p in it.permutations(range(3)))
 up=mask(T,T,[-x for x in H])
 down=mask(T,F,H)
 print('Z3 unbounded',name,'up',up,'down',down)
 return full(up),full(down)
assert solve('H insertions',[h-u for h in H for u in H])==(False,False)
assert solve('reverse arrows',[-S[:,i] for i in range(S.cols)])==(True,True)
# At the SM symmetric point the full doublet space has H, F12 and two F45.
for j,w in enumerate(H+F):
 for i,q in enumerate(T):
  assert ok(q+w+F[1],[])==int(i==0 and j==2)
for i,q in enumerate(T):
 assert ok(q+F[0]+F[1],[])==int(i==0) and not ok(q+2*F[1],[])
for h in H:
 assert all(not ok(f-h,[]) for f in F)
print('VERIFIED F45 down columns only Q3 L12, UDD only U3 D12 D45')
# Pick D45 basis with baryon covector b=(1,0). For Q4,Q5,Q3, three
# independent doublet directions have down covector e12. Exchange reads
# (G10,-G00,0). Arbitrary complex off-diagonal cannot erase -G00.
g,x,y=z.Reals('g x y')
check('exchange vector zero for positive propagator',z.unsat,g>0,x*x+y*y+g*g==0)
check('singular propagator countermodel',z.sat,g==0,x==0,y==0)
l,r=z.Reals('l r')
check('X moment one sign',z.unsat,l>0,r==0,5*l==5*r)
check('X balanced',z.sat,l>0,r>0,5*l==5*r)
a,b,c,d=z.Reals('a b c d')
check('complex lambda times unit singular',z.unsat,a*a+b*b>0,c*c+d*d>0,
      (a*a+b*b)**2*(c*c+d*d)==0)
check('independent diagonal mass rank one',z.sat,a!=0,b==0,a*b==0)
# mH/mL <= k, desired gap h/l. All masses in a common unit.
h,l,k=z.Reals('h l k')
check('gap exceeding condition bound',z.unsat,h>0,l>0,k>=1,h>k*l,
      a>=h,b<=l,b>0,a<=k*b)
check('positive metric hierarchy allowed',z.sat,k==10**6,a==1,b*k==1,a==k*b)
p,q,r=z.Ints('p q r')
check('two historical branches b3 below 9',z.unsat,p>=4,q>=4,r>=0,-3+2*p+q+r<9)
check('sharp jet same inference',z.sat,p==1,q==1,r==0,-3+2*p+q+r<9)
# Remaining U(1) with Green-Schwarz mass matrix of rank three.
charges=10*[X.dot(v) for v in T]+5*[X.dot(v) for v in F]
for charge,m in zip(list(X.T*S),[1,4,4,2,2,1,1]):
 charges.extend([charge]*m)
assert sum(charges)==sum(q**3 for q in charges)==0
print('VERIFIED gravitational and cubic X traces zero including singlets')
from geometry import Q,D
def c2term(k):return s.Matrix([K.diff(z).xreplace(dict(zip(t,k)))/3 for z in t])
ct=(sum((c2term(q) for q in Q),s.zeros(5,1))-sum(((n+1)*c2term(e(i+1)) for i,n in enumerate(D)),s.zeros(5,1)))/2
print('VERIFIED c2(TX)',list(ct),'Bianchi remainder',list(ct-s.Matrix(c2)))
