"""Independent degree and charge checks. No use of prior residue data."""
from itertools import product
import sympy as s
import z3 as z
# (multiplicity, q1,q2, R-superfield, L, single C, doubled alternative C)
chirals=[(3,1,0,0,0,0,1),(3,0,1,0,0,0,1),(1,-1,-1,1,1,1,0),(1,-2,-2,1,1,1,0),
         (2,-1,-1,1,1,0,2),(2,-1,-1,1,-1,0,-2),(1,4,4,1,1,0,0)]
fermis=[(3,1,0,0,-1,0,1),(3,0,1,0,-1,0,1),(6,0,0,0,-1,0,0),(1,-3,-3,1,0,1,0),(1,-4,-4,0,-1,0,0)]
def anomaly(a,b):
 return sum(sign*q[0]*q[a]*(q[b]-int(sign==1 and b==3)) for sign,block in [(1,chirals),(-1,fermis)] for q in block)
for a in [1,2]:
 V=[anomaly(a,b) for b in range(1,7)]
 print('gauge axis',a,'mixed gauge,r,l,c,c2',V)
 assert not any(V) and sum(q[0]*q[a] for q in chirals)==0
a,b,k,m,x,y,h=z.Ints('a b k m x y h')
d=a+b
def check(msg,expect,*args):
 S=z.Solver()
 S.add(*args)
 r=S.check()
 print(msg,r)
 assert r==expect
no,yes=z.unsat,z.sat
eff=[a>=0,b>=0]
for i in [1,2]:
 check(f'p or Sigma degree multiplier {i}',no,*eff,-1-i*d>=0)
check('positive spectator with zero modes',yes,*eff,d==1,4*d-1>=0)
check('positive cone runaway',no,x>=0,y>=0,h>=0,x+y+h>0,x+4*h==0,y+4*h==0)
check('opposite spectator cone alone',yes,x>=0,y>=0,h>0,x-4*h==0,y-4*h==0)
check('opposite spectator actually has sections',no,*eff,-1-4*d>=0)
check('formal moment level with missing first block and active spectator mass',no,a<0,x==0,y>=0,h>=0,x-h>0)
# excess measure + holomorphic vertices
check('invariant Kähler correlator at finite insertion order',no,*eff,k>=0,m>=0,-d-2*d+3*d+1+k+m==0)
check('meromorphic rival',yes,*eff,k==-1,-d-2*d+3*d+1+k==0)
check('second symmetry',no,*eff,k>=0,m>=0,x>=0,y>=0,3*(a+1)+3*(b+1)-3*d-4*d+4*d+2*k+4*m+4*x+6*y==0)
# Basis a=dual x plane, b=dual y plane, c=bilinear hyperplane.
A,B,C=s.symbols('A B C')
U=B+C
R=A+B+2*C
K=-3*A-3*A-6*U
E=21*A+21*U
V=A+2*U+6*A+8*U-3*U
H=2*((A+2*U)-(-3*A-2*U))
for name,eq in [('raw',V+H-K-E),('K',-5*A-5*B-4*C-K-R),('E',E-(15*A+15*B+9*C)-6*R),
                ('V',V-(6*A+6*B+5*C)-R),('H',H-(6*A+6*B+4*C)-2*R)]:
 print(name,'residual',s.expand(eq))
 assert s.expand(eq)==0
# y=(u,zv). Restriction of bidegree (k,k) to graph in the basis of monomials,
# divided by relations x0 y1=z x1 y0. For each i+j exponent on v, use least j.
for k in [1,2,3]:
 cols=[(min(k,l),max(0,l-k)) for l in range(2*k+1)]
 diag=[j for i,j in cols]
 print('target',k,'Smith orders',diag,'sum',sum(diag))
 assert sum(diag)==k*(k+1)//2
# hidden determinant, two copies of H^1(-3) paired with H^0(1)
# Bezoutian of quadratics U=a u²+b uv+c v² and V=d u²+e uv+f v²
u,v,w,t=s.symbols('u v w t')
a,b,c,d,e,f,r,g,z=s.symbols('a b c d e f r g z')
def bez(P,Q):
 F=s.cancel((P*Q.xreplace({u:w,v:t})-Q*P.xreplace({u:w,v:t}))/(u*t-v*w))
 return s.Matrix(2,2,lambda i,j:s.expand(F).coeff([u,v][i]).coeff([w,t][j]))
P=a*u*u+(b+z*r)*u*v+z*c*v*v
Q=d*u*u+(e+z*g)*u*v+z*f*v*v
H=bez(P,Q)
assert all(s.expand(H[i,j].subs(z,0))==0 for i,j in [(0,1),(1,0),(1,1)])
assert s.expand(H.det()).coeff(z,1)!=0
print('single hidden Bezoutian linear coefficient',s.factor(s.expand(H.det()).coeff(z,1)))
