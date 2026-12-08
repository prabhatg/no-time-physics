"""Rational lower/upper trace-distance bounds for this one-excitation experiment."""
from fractions import Fraction as F
from math import isqrt


def square_root(value):
    precision=10**45
    low=isqrt(value.numerator*precision**2//value.denominator)
    return F(low,precision),F(low+1,precision)


def absolute_interval(lo,hi):
    return max(F(0),lo,-hi),max(abs(lo),abs(hi))


def difference(a,b):
    return absolute_interval(a[0]-b[1],a[1]-b[0])


def lock_marginal(raw1,raw2,err):
    # Conditional amplitudes are converted to the unique two-mode marginal.
    def data(r):
        mass,s_a,n_a,n_b,*_=r
        return n_b/mass, n_a/mass, (mass-n_a-n_b)/mass, s_a/mass
    v,a,s,q=[x-y for x,y in zip(data(raw1),data(raw2))]
    # Sum of absolute eigenvalues of a Hermitian 2x2: max(|tr|, eigengap).
    sqrt_lo,sqrt_hi=square_root((s-a)**2+q*q)
    tr=abs(s+a)
    return max(F(0),(abs(v)+max(tr,sqrt_lo))/2-err),(abs(v)+max(tr,sqrt_hi))/2+err


def root_distances(b1,b2,x1,x2):
    qb=difference(b1,b2)
    x_ab=difference(x1,x2)
    return (qb[0]/2,qb[1]/2),(
        square_root(qb[0]**2+x_ab[0]**2)[0]/2,
        square_root(qb[1]**2+x_ab[1]**2)[1]/2)
