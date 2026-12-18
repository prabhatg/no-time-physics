"""Rational, count-based and spectroscopic rivals."""
from math import *
from scipy.special import jv
from scipy.stats import poisson
import numpy as np
from fractions import Fraction as Q
from scipy.integrate import quad
U=.3440434108371;c=sqrt(6)/(2*pi);q=.5333424668627
def tail(t):
    return -c*U*jv(2,sqrt(U)*t)/(2*pi*t*t) if t else -c*U**2/(16*pi)
for r in [1,1.375,1.5,4,16]:
    m=4*r**2/sqrt(6)
    assert m>4*U
    print('rational',r,'endpoint stable, inverse discriminant %.6f'%(m*m-4*m/q))
    for t in [1,4,10]:
        a=pi*r**4/24
        mu=a*t**4
        lo,hi=poisson.interval(1-1.e-11,mu)
        k=np.arange(max(1,lo),hi+1)
        u=(k/a)**.25
        # normalize included probabilities to reduce cancellation at large mean
        v=poisson.pmf(k,mu)
        f=exp(-mu)
        y=tail(0)*f+(1-f)*np.average(-c*U*jv(2,sqrt(U)*u)/(2*pi*u*u),weights=v)
        b=(1+c*U)*r*r/(2*pi*sqrt(6))*f
        check=quad(lambda s:-c*sqrt(s)*jv(1,sqrt(s)*t)/(4*pi*t),0,U)[0]
        assert abs(check-tail(t))<1.e-12
        print('time',t,'continuum, tail, total %.9g %.9g %.9g'%(tail(t),y,b+y))
# t=2,N=1: mu_B=e² mu_A/4. Match both normalizations,
# cap band weight, and full moments through degree two on cap (four on A).
import sympy as sp
e=[Q(1,100),Q(1,10),Q(1),Q(2),Q(3)]
rows=[[x*x if x<=Q(1,10) else 0 for x in e]]+[[x**k for x in e] for k in [0,2,4]]
z=sp.Matrix(rows).nullspace()[0]
def part(sign):
    a=[max(Q(sign*x),0) for x in z]
    return [x/sum(a) for x in a]
def ex(a,k):return sum(x*y**k for x,y in zip(a,e))
# each side has same second moment; add common high or low line to set it to four
a,b=part(1),part(-1)
line=Q(4) if ex(a,2)<4 else Q(1)
f=(4-line**2)/(ex(a,2)-line**2)
e.append(line)
pairs=[]
for v in [a,b]:
    A=[x*f for x in v]+[1-f]
    B=[x*y*y/4 for x,y in zip(A,e)]
    assert min(A+B)>=0 and sum(A)==sum(B)==1
    print('A lines',*e,'weights',*A)
    print('B weights',*B)
    print('band A B',float(sum(A[:2])),float(sum(B[:2])))
    pairs.append((sum(B[:2]),ex(B,2),ex(A,4),sum(A[:2])))
assert pairs[0][:3]==pairs[1][:3] and pairs[0][3]!=pairs[1][3]
