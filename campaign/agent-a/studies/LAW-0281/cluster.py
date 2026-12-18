"""Connected coefficients on the periodic Freudenthal complex."""
from itertools import product,permutations
from math import comb,factorial as fac
from collections import Counter
from fractions import Fraction as F
import sympy as sp
from flint import arb as A,ctx
ctx.prec=128
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
O=(0,)*4
stars=[]
for axes in permutations(range(4)):
    p=[O]
    for i in axes:p.append(add(p[-1],tuple(int(i==j) for j in range(4))))
    for c in p:stars.append(frozenset(sub(x,c) for x in p if x!=c))
assert len(set(stars))==120
# symbolic square-free coefficients after integration over two independent chiralities
z=sp.symbols('z0:4')
poly=sp.Poly(((1-sum(z))**2+sum(z[i]*z[j] for i in range(4) for j in range(i)))**2,*z)
coeff=[int(poly.coeff_monomial(sp.prod(z[:j]))) for j in range(5)]
r=[sum(F(comb(k,j)*coeff[j]*fac(4-j)**2,fac(4)**2) for j in range(k+1)) for k in range(5)]
print('square-free terms and r(k)',coeff,*r)
assert r[0]==1 and all(0<t<1 for t in r[1:])
# Second check: if k=1, there are no loops, det = (ab-y)^4.
assert r[1]==1-F(4,16)
weight=F(16*24**2,2*120**2)
print('one paired star',weight)
hist=Counter()
for a,b in product(stars,repeat=2):
    overlap=Counter(sub(i,j) for i,j in product(a,b))
    forbidden=set(a)|{sub(O,j) for j in b}|{O}
    for d in set(overlap)|forbidden:hist[d,(-1 if d in forbidden else overlap[d])]+=1
coef=Counter()
for (d,t),count in hist.items():
    coef[d]+=count*((0 if t<0 else r[t])-1)
for u in range(-1,5):print('overlap',u,'count',sum(v for (d,t),v in hist.items() if t==u))
assert all(coef[d]==coef[sub(O,d)]<=0 for d in coef)
print('displacements',len(coef),'sum',sum(coef.values()))
print('Kuniform lambda^2, lambda^4 per trace^2 at m=1',-4*weight*120,-8*weight**2*sum(coef.values()))
def arb(f):return A(f.numerator)/f.denominator
for name,n in [('axis',(0,0,0,1)),('oblique',(1,1,0,0)),('reflected',(1,-1,0,0))]:
    spectrum=Counter()
    for d,t in coef.items():spectrum[abs(sum(x*y for x,y in zip(n,d)))]+=t
    q2=sum(x*x for x in n)
    limit=2*weight**2*sum(t*k*k for k,t in spectrum.items())/q2
    print(name,'histogram', sorted(spectrum.items()),'limit',limit)
    for N in [4,8,16,32,64,128,256]:
        q=A.pi()*2/N
        value=4*arb(weight)**2*sum(arb(t)*(1-(q*k).cos()) for k,t in spectrum.items())/(q2*q*q)
        assert value<0
        print(name,N,'gradient at m=1/2,1,2',*(v.str(10) for v in [value*65536,value,value/65536]))
