"""Exploratory model tests following B #610. Exact tensors, ring and count spectra."""
import numpy as np
import sympy as s
import z3
from itertools import permutations,product,combinations
from math import comb
from collections import Counter
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=150
def check(name,*args,yes=False):
    z=z3.Solver();z.add(*args)
    assert z.check()==(z3.sat if yes else z3.unsat)
    print(name,z.check())
    if yes:print(' ',sorted((str(x),str(z.model()[x])) for x in z.model()))
def eps(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
E=np.zeros((4,)*4,dtype=int)
for p in permutations(range(4)):E[p]=eps(p)
I=np.eye(4,dtype=int)
D=np.einsum('ac,bd->abcd',I,I)-np.einsum('ad,bc->abcd',I,I)
T=E+D
assert np.array_equal(sum(eps(p)*T.transpose(p) for p in permutations(range(4))),24*E)
pairs=list(combinations(range(4),2))
J=s.Matrix([[int(E[a,b,c,d]) for c,d in pairs] for a,b in pairs])
R=s.diag(*[-1 if 3 in p else 1 for p in pairs])
assert J**2==s.eye(6) and J*R==-R*J
assert (R*J).T==-R*J and (R*J)**2==-s.eye(6)
assert (R*(s.eye(6)+J)*R)==s.eye(6)-J
print('wedge',J.eigenvals(),'reflected spectrum', (R*J).eigenvals(),'symmetric part rank', (R*J+J*R).rank())
A=s.diag(1,1,1,-1)
for title,M in [('1|3',A),('2|2 skew completion',R*J),('two-form vs triangle',J),('positive hopping',s.eye(4))]:
    B=M if title=='positive hopping' else s.Matrix.vstack(s.zeros(M.rows).row_join(M),M.T.row_join(s.zeros(M.cols)))
    print(title,B.eigenvals())
for name,U in [('volume',E),('ordered plus',T),('ordered minus',E-D)]:
    c=int((U*U).sum())
    for i in range(4):
        M=np.moveaxis(U,i,0).reshape(4,-1)
        assert np.array_equal(M@M.T,np.eye(4,dtype=int)*(c//4))
    print(name,'square',c,'star',F(16*c,2*120**2),'one-axis',c//4)
    assert c in (24,48)
    print('relative harmonic at side 4, unnormalized convention',8*F(4,5)**4*F(c,24)**2)
# Weight transfer for separated signals. Normalize the projected interaction by 1/sqrt(2).
for n in (128,2048,10368):
    z=F(1,75)**n
    assert (F(2,75)/2)**n==z and (F(2,75)/2)**(n-1)==75*z
    print('K=0 normalized old sites',n,'monomer-pair single coefficient ratio',1,'four-mark ratio',1)
x,y,u=z3.Reals('x y u')
check('self-dual real reflection closed',x==y,x==-y,x*x+y*y>0)
check('compensated spatial reflection plus subspace possible',x==y,x==1,yes=True)
check('volume interference',x*x+y*y==0,x!=0)
check('hopping PSD',x>=0,y>=0,u*u<=x*y,x*y-u*u<0)
check('unequal positive coefficients allowed by sign alone',x==1,y==2,x>0,y>0,x!=y,yes=True)
# Fock space area and volume via local occupancies. Trace sums restricted to three arms.
area=Counter();vol=Counter();sp=0
for a,b,d in product(range(5),repeat=3):
    w=comb(4,a)*comb(4,b)*comb(4,d)
    area[a*b]+=w;vol[a*b*d]+=w;sp+=w*(a-b)**2
assert sum(area.values())==sum(vol.values())==4096 and sp==8192
print('area multiplicities',sorted(area.items()))
print('volume multiplicities',sorted(vol.items()))
# Cross hopping norm counts one for each occupied-vacant transition.
sx=sum(sum(((word>>i)^(word>>(4+i)))&1 for i in range(4)) for word in range(256))
assert sx==512
print('normalized infinite-temperature plus and cross norms',F(sp,4096),F(sx,256))
# Three unequal times control: H=0 gives no restoring force, even at a smallest nonzero volume.
check('zero volume admitted',x==1,y==1,u==0,x*y*u==0,yes=True)
# Geometry test: logarithmic coefficient ratio vs conditional leading response length.
lam=(arb(76)/55).log()
a=(arb(5)/4).log()
print('formal ratio',(lam/a).str(16))
for den in [1,4,8]:
    slope=(arb(5*den)/4).log()
    ratio=lam/slope
    print('effective |Lb|=1/'+str(den),'ratio',ratio.str(14),'conditional Fisher', (8*lam**2/(ratio**4)).str(12))
print('absolute N=8 over N=4 leading ratios',F(1,5)**4,F(1,10)**4)
