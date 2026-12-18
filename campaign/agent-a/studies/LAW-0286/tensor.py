"""Raw ordered-pair Gram, exact primitive-direction projections, projected rivals."""
from itertools import product,permutations,combinations
from fractions import Fraction as F
from math import gcd
from collections import Counter
import numpy as np
import sympy as sy
import z3 as z
pairs=list(product(range(4),repeat=2))
G=np.array([[int(len(set(a+b))==4) for b in pairs] for a in pairs],dtype=object)
print('ordered Gram per c')
for row in G:print(''.join(map(str,row)))
assert sy.Matrix(G).eigenvals()=={2:3,-2:3,0:10}
print('eigenvalues 2 x 3, -2 x 3, 0 x 10')
U=np.ones(4,dtype=object)
S=np.array([[-1,-1,-1],[-1,1,1],[1,-1,1],[1,1,-1]],dtype=object)
flat=lambda x,y:np.outer(x,y).flatten()
assert flat(U,U)@G@flat(U,U)==24
for a in S.T:
    assert flat(U,a)@G@flat(U,a)==-8 and flat(a,a)@G@flat(a,a)==24
print('uniform pair 24, scalar times axis -8, axis times same axis 24')
def q(h):return (S@h@S.T).flatten()
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def cross(x,y):return np.array([x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)],dtype=object)
def tt(n):
    L=dot(n,n)
    u=cross(n,[1,0,0] if n[1] or n[2] else [0,1,0])
    v=cross(n,u)
    P=L*np.outer(u,u)-np.outer(v,v)
    C=np.outer(u,v)+np.outer(v,u)
    assert not (P@n).any() and not (C@n).any() and np.trace(P)==np.trace(C)==0
    x,y=q(P),q(C)
    a,b,d=x@G@x,x@G@y,y@G@y
    norm=dot(u,u)**2
    factor=32*L*norm
    tr=F(a,L*factor)+F(d,factor)
    det=F(a*d-b*b,L*factor**2)
    s=F(sum(t**4 for t in n),L**2)
    xyz=F((n[0]*n[1]*n[2])**2,L**3)
    assert tr==(3*s-1)/2 and det==27*xyz-(1+3*s)/2
    if not det:assert a==b==d==0
    else:assert det<0
    return tr,det
counts=Counter()
for n in product(range(-4,5),repeat=3):
    if gcd(*n)!=1:continue
    tr,det=tt(np.array(n,dtype=object))
    counts['null' if not det else 'indefinite']+=1
    if n in [(0,0,1),(0,1,1),(1,1,1),(1,2,3)]:print('normal',n,'trace',tr,'det',det)
print('directed primitive tests',sorted(counts.items()))
assert counts['null']==8
def check(name,*args,yes=False):
    solver=z.Solver()
    solver.add(*args)
    result=solver.check()
    assert result==(z.sat if yes else z.unsat)
    print(name,result)
    if yes:print(' ',sorted((str(x),str(solver.model()[x])) for x in solver.model()))
x,y,w=z.Reals('x y z')
d=54*x*y*w-1-3*(x*x+y*y+w*w)
normal=[x+y+w==1,x>=0,y>=0,w>=0]
check('positive determinant',*normal,d>0)
check('zero away from body diagonal',*normal,z.Or(x!=y,y!=w),d==0)
check('body diagonal',*normal,d==0,yes=True)
check('leading null can lift negatively',x==0,y==-1,w==x+y,w<0,yes=True)
# A leaf permutation must send each pair to its complement if all pair norms are strictly positive.
p=[z.Int('p'+str(i)) for i in range(4)]
domain=[z.Distinct(p),*[z.And(i>=0,i<4) for i in p]]
constraints=[z.And(*[p[h]!=k for h in (i,j) for k in (i,j)]) for i,j in combinations(range(4),2)]
check('leaf lift',*domain,*constraints)
check('one complemented pair',*domain,constraints[0],yes=True)
check('four distinct times consistent transformed first leaf',p[0]>=0,p[0]<4,*[z.And(p[0]!=0,p[0]!=j) for j in (1,2,3)])
# Even independent leaf permutations at the two heights fail.
r=z.Int('r')
check('one slot all mates',r>=0,r<4,*[z.And(r!=0,r!=j) for j in (1,2,3)])
for perm in permutations(range(4)):
    P=np.array([pairs.index((perm[i],perm[j])) for i,j in pairs])
    assert np.array_equal(G[P][:,P],G)
    assert any(G[P[k],k]==0 for k,(i,j) in enumerate(pairs) if i!=j)
# C=G/2 is complement on symmetric off-diagonal states, C G=2 projector.
assert np.array_equal(G@G@G,4*G)
assert sy.Matrix(G@G).eigenvals()=={4:6,0:10}
print('independent-pair repair eigenvalues 2 x 6, 0 x 10')
J=np.eye(4,dtype=object)
def tprod(i,j):return flat(J[i],J[j])
# Positive pair rival, natural metric and proposed repair all agree on the scalar calibration.
assert flat(U,U)@(G@G)@flat(U,U)==48
check('weak neutral harmonic common twist only',x!=0,x==-x)
check('relative sign',x==1,y==-1,x*y==-1,yes=True)
check('Poisson indistinguishable',x==3,y==10,w==5,2*x*w==x*y,yes=True)
check('absolute tick extra standard',x>0,x*w==x*y,w!=y)
check('subdivision',x==1,y==2,w==2,2*x*y==2*w,yes=True)
check('coefficient sign exclusion',482625*x==117647488,x<=0)
