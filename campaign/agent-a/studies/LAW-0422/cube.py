"""Analytic gate witness. No experimental data or fitted targets."""
from itertools import product,permutations
import sympy as s
from math import acos, pi
from fractions import Fraction
x=s.Symbol('x')
arcs=[(i,i^b) for i in range(8) for b in (1,2,4)]
U=s.Matrix(24,24,lambda i,j:(s.Rational(2,3)-int(arcs[i][1]==arcs[j][0]))*int(arcs[i][0]==arcs[j][1]))
assert U.T*U==s.eye(24)
# Equal-amplitude local probe; real overlaps, no clock at hidden sites.
P=s.Matrix(24,8,lambda i,j:int(arcs[i][0]==j)/s.sqrt(3))
assert P.T*P==s.eye(8)
V=P
for n in range(6):
    M=P.T*V
    print('order',n,'targets 0,1,3,7',*[M[t,0] for t in (0,1,3,7)])
    for i,j in product(range(8),repeat=2):
        k=(i^j).bit_count()
        if n<k:assert M[i,j]==0
        if n==k:
            # Separate direct count over orderings of the changed bits.
            bits=[b for b in (1,2,4) if (i^j)&b]
            count=sum(1 for _ in permutations(bits))
            ref=1 if k==0 else count*s.Rational(1,3)*s.Rational(2,3)**(k-1)
            assert M[i,j]==ref
    V=U*V
A=s.Matrix(8,8,lambda i,j:int((int(i)^int(j)).bit_count()==1))/3
# Independent metric-line calculation: H cos(theta) on vertices.
p=A.charpoly(x).as_expr()
q=U.charpoly(x).as_expr()
mapped=s.cancel((x*x-1)**4*(2*x)**8*p.subs(x,(x+1/x)/2))
assert s.expand(q-mapped)==0
print('metric vertex polynomial',s.factor(p))
print('arc polynomial',s.factor(q))
angles=[]
for weight in range(4):
    r=1-2*s.Rational(weight,3)
    for h in range(8):
        if h.bit_count()==weight:
            v=s.Matrix([(-1)**((i&h).bit_count()) for i in range(8)])
            assert A*v==r*v and v[0]!=0
    if 0<weight<3:angles.append(acos(float(r)))
print('theta/pi and gap/pi',*[f'{a/pi:.12f}' for a in angles+[angles[1]-angles[0]]])
# A symmetric launch from zero has probabilities given by squared projections.
# The projections are snapshots in separately terminated copies.
print('opposite probability snapshot',Fraction(8,9)**2)
# Compare one inserted identical, absorbing receiver at opposite vertex.
incoming=[i for i,(a,b) in enumerate(arcs) if b==7]
y=P[:,0];total=0
for n in range(1,12):
    w=sum(y[i]**2 for i in incoming)
    for i in incoming:y[i]=0
    total+=w
    if n==3:assert w==s.Rational(64,81)
    if n%2==0:assert w==0
    y=U*y
    assert s.simplify(total+y.dot(y))==1
    if n in [3,5,7,11]:
        snapshot=(P.T*U**n*P)[7,0]**2
        print('readout',n,'snapshot',snapshot,'first',w,'by_order',total,'remaining',1-total)
