"""A single cold continuation covers all five certified incoming states."""
import sys
sys.path.insert(0,'.')
import bound as b
from bound import A,tube
y,v,K,Y,V,k=map(A,b.cases[b.light])
C=b.unit(b.light)
b.cold()
tube.idx=len(tube.rows)-1
r=tube.therm(A(0),C)[0]
# Hot radius < 5e-7 in A, 0 < Yactual < .00001.
# Thus both |dy|,|dv| < 6e-7*k.
st=b.start(r,Y,V,A('6e-7')*k)
st,(a,d,_,_),n=b.advance(C,st,A(0),b.xc,k=14,cap=.08)
cold=((a-y)**2+(d-v)**2/(1+a))/(1+a).sqrt()/K**2
print('cold ratio for common box',n,cold.str(9))
assert abs(cold-1)<A('3e-6')
