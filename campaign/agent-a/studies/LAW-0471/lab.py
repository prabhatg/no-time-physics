"""Prospective design only. No observed outcomes are supplied."""
from scipy.stats import binom
from math import log,sqrt,ceil
def plan(n,k,p,q):
    print('n k',n,k,'null alternative',p,q,'size power',format(binom.sf(k-1,n,p),'.10g'),format(binom.sf(k-1,n,q),'.10g'))
plan(100,90,.75,.95)
print('BF at hypothetical 90/100 only',format((.95/.75)**90*(.05/.25)**10,'.9g'))
print('conditional size with 2% arbitrary compromised rounds',format(binom.sf(89,100,.755),'.9g'))
print('minimum uniform per-site efficiency for p=.95',format(.95**(1/3),'.9g'))
r=.08712120482+.1369747069
q=.25+3*r
print('residue subset',format(r,'.10g'),'retention',format(4*r,'.10g'))
plan(100,90,.75,q)
def smallest(p,q):
    for n in range(1,20001):
        k=int(binom.isf(.001,n,p))+1
        if binom.sf(k-1,n,p)<=.001 and binom.sf(k-1,n,q)>=.95:
            plan(n,k,p,q)
            return
    raise ValueError()
smallest(.75,.95)
smallest(.75,q)
smallest(2/3,23/32)
# Two independent batches, probability shift in one preselected cell.
# McDiarmid/Hoeffding, difference of two means in [0,1] with n per batch.
d=3/32
print('drift at endpoint',d,'per arm one preselected cell',ceil(4*log(1000)/d**2))
print('per arm 256 cells, both signs',ceil(4*log(512000)/d**2))
