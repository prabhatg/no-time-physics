from fractions import Fraction as F
from math import sqrt
import numpy as np
import z3 as z
from flint import arb as A,ctx
ctx.prec=200
rng=np.random.Generator(np.random.PCG64(217271))
clock=[F(1,2),F(1)]
arm=[F(1),F(36,25),F(19,20),F(51,100)]
truth=[sqrt(.5),7/11]
def probs(ds):
    return [d**3/sum(x**3 for x in ds) for d in ds]
def read(vals,power):
    chords=[x**(1/power) for x in vals]
    if len(vals)==2:return chords[0]/chords[1]
    a,b,u,v=chords
    k=(a+b)/2
    d=(u*u-v*v)/(4*k)
    return sqrt(k*k+d*d-(u*u+v*v)/2)/k
def arb(x):return A(x.numerator)/x.denominator
err=A(0)
delta=A('.03')
for label,ds,t in zip(('clock','arm'),(clock,arm),truth):
    p=probs(ds)
    print(label,'conditional probabilities',*map(str,p))
    print('mean flags per offer (multiply by c)',sum(x**3 for x in ds)/len(ds)/64)
    small=rng.multinomial(1000,[float(q) for q in p])
    large=small+rng.multinomial(999000,[float(q) for q in p])
    for N,row in ((1000,small),(1000000,large)):
        test=read(row,6)
        print(label,N,*map(int,row),'sixth fourth relative-sixth-error','%.9f %.9f %.7f'%(test,read(row,4),test/t-1))
        if N==1000000: assert abs(test/t-1)<.05
    rel=A('1','.03')
    vals=[arb(x).sqrt()*rel.root(6) for x in ds]
    if len(vals)==2:bound=vals[0]/vals[1]*A(2).sqrt()
    else:
        a,b,u,v=vals
        k=(a+b)/2
        d=(u*u-v*v)/(4*k)
        bound=(k*k+d*d-(u*u+v*v)/2).sqrt()/k*11/7
    print('enclosed ratio to true',bound.str(9))
    assert bound>A('.95') and bound<A('1.05')
    err+=sum(2*(-1000000*arb(x)*delta**2/3).exp() for x in p)
print('joint failure bound',err.str(10))
assert err<A('.01')
# Contrasting the rare-pair law for Poisson.
for ds in (clock,arm):
    print('dilute Poisson expected sixth-root reading %.8f'%read([float(x**4) for x in ds],6))
# Rival at the level of unknown coincidence visibility.
p,q=z.Reals('p q')
S=z.Solver()
S.add(p>0,p<=1,q>0,q<=1,p==1,p==64*q)
assert S.check()==z.sat
print('common T and 2T coincidence flags with distinct gates',S.model())
S.add(p==q)
assert S.check()==z.unsat
print('add common gate',S.check())
u,v,mu,nu,a,b=z.Reals('u v mu nu a b')
S=z.Solver()
S.add(u>0,v>0,mu>0,nu>0,a>0,b>0,a*mu*u**2==a*nu*v**2,
      b*mu**2*u**3==b*nu**2*v**3,u!=v)
print('equal single and factorial means, distinct squared chords',S.check())
assert S.check()==z.unsat
