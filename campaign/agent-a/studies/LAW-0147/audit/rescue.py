"""Test whether order-four closed additions can cancel the order-six source."""
import sympy as s
x=s.symbols('s0:26')
p=s.zeros(26,1)
for line in open('branches/cubic0111.csv'):
    i,j,k,l,c=map(s.Rational,line.split())
    p[i]+=c*x[j]*x[k]*x[l]
a={u:{16:1,21:3,24:1}.get(j,0) for j,u in enumerate(x)}
J=p.jacobian(x).subs(a)
r=s.zeros(26,1)
from ast import literal_eval
entries,=[literal_eval(line.split("Serre entries ")[1]) for line in open("six.log") if line.startswith("order 6 Serre entries ")]
for j,v in entries:r[j]=s.Rational(v)
print('rank and augmented rank',J.rank(),J.row_join(r).rank())
for h in J.T.nullspace():
    if h.dot(r):print('left witness',h.todok(),h.dot(r))
assert J.rank()==11 and J.row_join(r).rank()==12
h=s.zeros(26,1);h[7]=s.Rational(5,2);h[17]=1
assert h.T*J==s.zeros(1,26) and h.dot(r)==18
from mixed import Base,wt
from itertools import product
base=Base('0111')
H=[]
for w in base.A:
    t,=set(map(wt,w))
    H.append(t)
print('Allowed single rotation(s) of order three with a of weight 1, no H1 weights 0 or 2:')
for g in product(range(3),repeat=5):
    if all(sum(a*b for a,b in zip(w,g))%3==1 for w in H): print(g)
# Require the subgroup on which weights of both components agree.
G0=[g for g in product(range(3),repeat=5) if sum((a-b)*c for a,b,c in zip(H[16],H[24],g))%3==0]
assert H[21]==H[24]
for n in range(1,7):
    allowed=[j for j,w in enumerate(H) if all(sum((a-n*b)*c for a,b,c in zip(w,H[16],g))%3==0 for g in G0)]
    print('allowed order',n,'indices',allowed)
    assert allowed==([3,5,16,19,21,24] if n%3==1 else [])
