"""Exact projection, strong coupling and calibration certificates."""
from fractions import Fraction as F
from flint import arb as R,acb as C,ctx
from math import comb
from sympy import Matrix,zeros,symbols,eye,factor
ctx.prec=160
t=symbols('t', real=True)
for n in range(1,9):
    D=zeros(n,n)
    for i in range(n):
        D[i,i]=t
        if i:D[i,i-1]=-1
    w=Matrix([t**i for i in range(n)])
    assert D.T*w==Matrix([0]*(n-1)+[t**n])
    B=D[:,:-1]
    assert (B.T*B-(1+t**2)*eye(n-1)).applyfunc(lambda x:x.expand())==Matrix(n-1,n-1,lambda i,j:-t if abs(i-j)==1 else 0)
    assert factor((B.T*B).det()-(w.T*w)[0])==0
print('symbolic slab 1..8 columns and restricted determinant passed')
for m in range(4):
    u=2*m
    s=sum(u**(2*j) for j in range(4))
    print('pi count, multiplicity, chirality, A1 weight, A4 weight, leakage^2',m,comb(3,m),(-1)**m,F(1,s),F(u**6,s),F(u**8,s))
for r in (1,2):
    roots=[]
    for j in (1,2,3,5,6,7):
        tau=C(0,R.pi()*j/4).exp()
        b=1-tau/r
        z0=b+(b*b-1).sqrt()
        z=z0 if abs(z0)<1 else 1/z0
        assert abs(z)<1 and ((z+1/z)/2-b).contains(0)
        roots.append((-1/abs(z).log(),j))
    best=next(x for x,j in roots if all(x>y or i==j or i==8-j for y,i in roots))
    print('r, envelope lengths with j=1,2,3,5,6,7',r,*(x.str(13) for x,j in roots))
    print('dominant length',best.str(14))
    print('A1 residue at pi/2',F(1,sum(r**(2*j) for j in range(4))))
g=10**6
assert 32**2*12<111**2 and 4**2*12<14**2 and 50*4*492<314**2
s=F(28,g-111)
width=6*(s+F(314,g))
tail=100*width+F(6,g)
print('sqrt(q), residual and weight inside .01',float(s),float(width),float(1-tail**2))
assert 1-tail**2>F(95,100)
a=R(5)/R(2).sqrt()
alpha=a.erfc()/2
p=F(249,1000);q=F(1,10**9)
assert F(1,4)-s>p and s*s<q
def ball(v):return R(v.numerator)/v.denominator
for n in (9,54):
    print('trials, any if original >=, any if repair <=',n,ball(1-(1-p)**n).str(16),ball(1-(1-q)**n).str(16))
assert ball(1-(1-p)**9)>R('0.90') and 54*ball(q)<alpha
assert ball((1-p)**54)<alpha
print('miss original at 54, 5 sigma',ball((1-p)**54).str(12),alpha.str(12))
