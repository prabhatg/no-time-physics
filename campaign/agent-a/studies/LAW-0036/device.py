"""Reversible monomial contact. Simulator exposes a relative phase to the instrument."""
from cmath import exp, pi
from math import sqrt

P = 17
rules = ('linear','kick','power')

def route(rule, m, packets):
    phase = 0
    for n in packets:
        assert 0 <= n < P
        extra = {'linear':0, 'kick':4*(m==n==2), 'power':4*(m+n>=P)}[rule]
        phase += n + extra
        m = (m+n)%P
    return m, phase%P

def ports(rule, q, m, left, right):
    """Return two mode amplitudes. Unobserved final memory must be identical."""
    (a,l),(b,r) = (route(rule,m,s) for s in (left,right))
    assert a==b
    return exp(2j*pi*q*l/P)/sqrt(2), -exp(2j*pi*q*r/P)/sqrt(2)
