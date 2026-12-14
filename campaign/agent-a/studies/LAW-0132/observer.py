"""Receives only binary labels at physical return contacts. Missing label is None."""
from fractions import Fraction
def commit(labels, upper=None):
    assert len(labels)==64
    if None in labels:return None
    p=(sum(labels)+4)//8
    if p not in range(1,8) or abs(sum(labels)-8*p)>1:return None
    low=8*p-int(upper!=1);high=8*p+int(upper!=0)
    return (int(p>=4),low,high,Fraction(low+high,2))
def count_from_ends(p,upper_start,upper_end):
    return 8*p+upper_start-upper_end
