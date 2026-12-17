"""Analytic extension controls. Exact rational bounds and real arithmetic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from sympy import symbols, expand, I, eye, zeros, Matrix, kronecker_product as kron
from z3 import SolverFor, Real, unsat
from flint import arb,ctx
ctx.prec=128
# Rational-polynomial upper bound independent of box. Half-angle variables.
u=symbols('u0:3')
W=sum(u)-1
s2=sum(v*(2-v) for v in u)
assert expand(W**2+s2-1-2*(u[0]*u[1]+u[1]*u[2]+u[0]*u[2]))==0
L=F(24,25)
Z=(4*L*(1+L)/(1-L)**3+4*L/(1-L)**2+1/(1-L))/5
assert Z==24005
cap=2*32*(1+11*Z)+1
assert cap==16899585
print('Wiener cap',Z,'shifted commutator cap',cap)
for j in (26,38):
    out=16*F(1+3*cap**2*10**4,2**(2*j))
    assert (out<F(1,100))==(j==38)
    print('overlap log2 Delta',j,'complement upper',out)
x,y,w,d=map(Real,'xywd')
s=SolverFor('QF_NRA')
s.add(d>=2**38,x*d*d<=8,y*d*d<=8*3*cap**2,w<=2*x+20000*y,100*w>=1)
assert s.check()==unsat
print('overlap loss of one percent',s.check())
t=2**26
two=F(4,t*t)+20000*(F(2,2**30)+F(4*25*608**2,t*t))
assert two<F(1,100)
print('both faces of last slab cell frozen, mirror complement upper',two)
# 16 weights of one irreducible chiral spinor, in doubled normalization.
omega=[v for v in product([-1,1],repeat=5) if sum(i==1 for i in v)%2==0]
assert len(omega)==16
for n in [1,3]:
    for axis in product(range(5),repeat=n):
        vals=[]
        for v in omega:
            z=1
            for a in axis:z*=v[a]
            vals.append(z)
        assert sum(vals)==0
assert all(tuple(-a for a in v) not in omega for v in omega)
Y=(-2,-2,-2,3,3)
assert Counter(sum(a*b for a,b in zip(v,Y)) for v in omega)==Counter(
    {2:6,-8:3,4:3,-6:2,12:1,0:1})
print('16 weights, all 5 linear and 125 ordered cubic traces zero, no opposite pair')
# Free overlap symbol and ordinary chiral generator in Hermitian convention.
sx=Matrix([[0,1],[1,0]])
sy=Matrix([[0,-I],[I,0]])
sz=Matrix([[1,0],[0,-1]])
B=kron(sx,eye(2))
T=kron(sz,eye(2))
G=[kron(sy,h) for h in [sx,sy,sz]]+[B]
assert all(a*b+b*a==int(a==b)*2*eye(4) for a,b in product(G,repeat=2))
H=2*B
assert H*T!=T*H and H*T+T*H==zeros(4)
D=B*H
assert T*D+D*T==D*T*D and T*(eye(4)-D)==-T
print('corner chiral operator flips sign')
# Low-energy Dirac exchange under a Euclidean angular average.
assert sum((a*a for a in G),zeros(4))==4*eye(4)
for p in G:
    averaged=sum((a*p*a for a in G),zeros(4))/4
    # gamma_mu gamma_p gamma_mu = -2 gamma_p, denominator shift halves vector
    assert -2*averaged==p
coeff=arb(3)/(8*arb.pi()**2)
alpha=arb(1)/(32*arb.pi())
assert (coeff/8-3*alpha/(2*arb.pi())).contains(0)
for a in [coeff,coeff/8,coeff/8*arb(128).log()]:
    n=int((a*10**12).floor().unique_fmpz())
    assert n<a*10**12<n+1
    print('Weisskopf endpoint ticks 1e-12',n,n+1)

# Exploratory tightening. Bound the Fourier l1 norm by the H2 norm.
from itertools import combinations_with_replacement
shell=sum(F(1,(1+i*i+j*j+k*k)**2) for i,j,k in product(range(-4,5),repeat=3))+F(26,4)
assert shell<15
for N in [16,32,64]:
    grid=[1-(arb.pi()*i/N).cos() for i in range(N+1)]
    z=arb(0)
    for idx in combinations_with_replacement(range(N),3):
        x,y,w=[grid[n].union(grid[n+1]) for n in idx]
        a,b,c=[grid[n] for n in idx]
        r=(1+2*(x*y+y*w+w*x)).intersection((1+2*(a*b+b*c+c*a)).union(arb(25)))
        f=1/r.sqrt()
        cyclic=[(x,y,w),(y,w,x),(w,x,y)]
        g=f+sum((1-a)*(b+c) for a,b,c in cyclic)*f**3-3*sum(
            a*(2-a)*(b+c)**2 for a,b,c in cyclic)*f**5
        z+=g.abs_upper()**2*{1:1,2:3,3:6}[len(set(idx))]
    print('Sobolev grid',N,'square-norm upper ticks 1e-5',int((z/N**3*100000).ceil().unique_fmpz()))
assert z<N**3 and shell<4**2
cap=2*32*(1+11*4)+1
out=16*F(1+3*cap**2*10**4,2**52)
assert out<F(1,1000)
print('refined overlap complement upper at Delta=2^26',out)
