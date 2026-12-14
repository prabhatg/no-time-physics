"""Shared exact interval primitives, with a rational decimal grid."""
from fractions import Fraction as F
from math import isqrt

GRID=10**44


def lower(x):
    x=F(x)*GRID
    return F(x.numerator//x.denominator,GRID)


def upper(x):
    return -lower(-x)


def enclosing(x, radius=0):
    return [str(lower(x-radius)),str(upper(x+radius))]


def root_bounds(x):
    x=F(x)
    if x<0:
        raise ValueError("Negative square-root argument")
    j=isqrt((x.numerator*GRID**2)//x.denominator)
    lo=F(j,GRID)
    return lo,lo if lo*lo==x else F(j+1,GRID)


def dump(path, data):
    import json
    with path.open("x") as out:
        json.dump(data,out,sort_keys=True,separators=(",",":"),allow_nan=False)
        out.write("\n")
