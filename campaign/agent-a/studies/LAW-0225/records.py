from flint import arb as A,ctx
from fractions import Fraction as Q
from math import comb
import sympy as s
ctx.prec=180
h,H,k,u=s.symbols('h H k u',positive=True)
D=h+H-k*h*H
J=s.integrate((u+h)*(H-u+k*H*u),(u,-h,0))+s.integrate((u+h-k*h*u)*(H-u),(u,0,H))
F=s.factor(6*J/(D*(h+H)**2))
assert s.cancel(F-1-2*k*h*h*H*H/(D*(h+H)**2))==0
assert s.cancel(F.subs(H,h)-(4-k*h)/(4-2*k*h))==0
print('volume ratio',F)
def fmt(z):return '%.9g'%float(z)
for t in ['0','.05','.2','.4','.8','1.2']:
    z=A(t)
    f=(4-z)/(4-2*z)
    arm=(2*f-1).sqrt()
    assert arm*A(2).sqrt()/10<1
    print('t,F,D/T,flat T ratio,flat D ratio',t,*map(fmt,[f,arm,f.sqrt().sqrt(),f.sqrt().sqrt()/arm]))
    for n in [6,9,12]:
        N=10**n
        d=(48*A(160).log()/N).sqrt()
        r=(1+d)/(1-d)
        tlo=1/r.sqrt().sqrt(); thi=1/tlo
        dlo=tlo*((2*f/r-1)/(2*f-1)).sqrt()
        dhi=thi*((2*f*r-1)/(2*f-1)).sqrt()
        fp=1/(2-z)**2
        info=N*fp**2/(8*f*(f-A(1)/8))
        print(n,*map(fmt,[tlo,thi,dlo,dhi,info]),tlo>A('.99') and thi<A('1.01'),dlo>A('.99') and dhi<A('1.01'))
# Off-center tags: geometrical separation of the null fronts on the actual impulse.
for j in [1,2,3]:
    H0=Q(j); h0=Q(1); k0=Q(2,5)
    sep=h0+H0-k0*h0*H0
    f0=1+2*k0*h0*h0*H0*H0/((h0+H0)**2*sep)
    arm2=4*h0*H0/((h0+H0)*sep)
    print('off-center H/h,F,true (D/T)^2,assumed (D/T)^2',j,f0,arm2,2*f0-1)
# Independent thinning that preserves the within-half counts at flat exposure.
for t in [Q(1,5),Q(4,5)]:
    f=(4-t)/(4-2*t)
    keep=(1-Q(1,8))/(f-Q(1,8))
    assert keep*(f-Q(1,8))==1-Q(1,8)
    print('flat count imitation, retention outside halves',t,keep)
# Conditional on fixed F: normalized total Poisson mean lambda with prior Gamma(2,rate).
for n in [0,3,10]:
    prob=lambda b:Q((n+1)*b**2,(b+1)**(n+2))
    print('N evidence both rate1,alternative rate2, BF matched, BF unmatched',n,prob(1),prob(2),prob(1)/prob(1),prob(1)/prob(2))
# Paired randomized assignment within adjacent pairs.
print('drift additive biases block, alternating, paired sd, 95% bound',
      Q(50,1000),Q(1,1000),fmt(A('.001')/A(50).sqrt()),fmt(A('.001')*(2*A(40).log()/50).sqrt()))
for t in [Q(0),Q(1,100),Q(1,10),Q(1)]:
    print('tracking coefficient, inferred/true',t,1+t)
