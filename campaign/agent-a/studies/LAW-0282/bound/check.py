from itertools import permutations, product
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb
from flint import arb as A,ctx
import z3 as z
ctx.prec=128
def pr(*v):print(*(x.str(10) if isinstance(x,A) else x for x in v))

def sites(n):
    c=Counter()
    around=defaultdict(list)
    for x in product(range(n), repeat=4):
        for p in permutations(range(4)):
            s=list(x)
            vertices=[tuple(s)]
            for j in p:
                s[j]=(s[j]+1)%n
                vertices.append(tuple(s))
            cell=frozenset(vertices)
            assert len(cell)==5
            for v in cell:around[v].append(cell)
            c[cell]+=1
    assert set(c.values())=={1}
    assert len(c)==24*n**4
    assert {len(a) for a in around.values()}=={120}
    start=(0,0,0,0)
    root=set(around[start])
    linked=set()
    for f in root:
        for v in f:
            for g in around[v]:
                if f!=g:linked.add(frozenset([f,g]))
    # tree generating function (1+z T^4)^120 at depth two
    upper=comb(120,2)+120*4*120
    pr('period, cells, root incidence, linked pairs, tree cap',n,len(c),len(root),len(linked),upper)
    assert 0<len(linked)<=upper
for n in [4,5]:sites(n)

T=F(7,6)
C=F(6,5)
a=F(1,3000)
assert (1+a*(T*C)**4)**120 < T
assert F(1,3049)<a
assert F(1,6100)>F(1,10**8)*(4096+3072)
pr('lambda or kappa cap (m=1)',1/(A(6100)*4096),1/(A(6100)*3072))
for x in [A(0),1/A(6100),1/A(3050)]:
    u=(2*x).exp()-1
    tree=(1+u*(A(7)/5)**4)**120
    pr('w, simplex bound, forest update, certified by fixed T',x,u,tree,tree<A(7)/6)
    assert tree>0
assert (1+((A(1)/3050).exp()-1)*(A(7)/5)**4)**120<A(7)/6
assert (1+((A(1)/1525).exp()-1)*(A(7)/5)**4)**120>A(7)/6
norm=2*256**2*(C*T)**6
pr('m^4 scaled connected prefactor',norm)
pr('xi_max(steps)',1/A(2).log())
def tail(r):return 1696+1184*r+384*r*r+128*r**3
assert tail(1)==2*1696
shell=lambda r:(2*r+1)**4-(2*r-1)**4
for j in range(1,75):assert 2*tail(j)-tail(j+1)==2*shell(j)
L=1+shell(1)+shell(2)+4*tail(3)//8
assert L==6705
pr('m^4 scaled susceptibility cap',norm*L,float(norm*L))
# finite cubature for a single character moment, using independent quaternion coordinates
axis=[-1,1,0,0,0,0,0,0]
values=[F(a+b,1) for a,b in product(axis,repeat=2)]
assert sum(values)==0 and sum(v*v for v in values)==len(values)*F(1,2)
pr('Haar bivector second moment',F(1,2))
# monomer control by differentiating two independent edge source components
import sympy as s
t=s.symbols('t0:4')
u=s.symbols('u0:4')
def mono(A,B=None):
    return s.Poly((1+sum(x*x for x in A+(B or ())))**4,*A+ (B or ()))
p=mono(t)
q=mono(t,u)
off=sum((4 if i==j else 1)*q.coeff_monomial(t[i]*t[j]*u[i]*u[j]) for i,j in product(range(4),repeat=2))
mean=sum(2*p.coeff_monomial(x**2) for x in t)
var=sum((24 if i==j else 4)*p.coeff_monomial(t[i]**2*t[j]**2) for i,j in product(range(4),repeat=2))-mean**2
assert (mean,var,off)==(32,128,192)
pr('m=1 diagonal mean, diagonal variance, off-diagonal variance',mean,var,off)
def ck(key,expected,*conds):
    solver=z.Solver()
    solver.add(*conds)
    q=solver.check()
    print(key,q)
    assert q==expected
w,u,y,e,h=z.Reals('w u y e h')
d,r,n=z.Ints('d r n')
ck('activity',z.unsat,6100*w<=1,u>=0,u*(1-2*w)<=2*w,3000*u>=1)
ck('deletion',z.unsat,y>0,6*e<=y,y-h<=e,z.Or(h<=0,5*y>6*h))
ck('disjoint low order',z.unsat,n>=0,n<d,r<=n,r>=d)
ck('outside certificate',z.sat,w==1/z.RealVal(3050),u*(1-2*w)==2*w,3000*u>1)
ck('boundary ratio',z.sat,6*e==y,y>0,y-h==e,6*h==5*y)
