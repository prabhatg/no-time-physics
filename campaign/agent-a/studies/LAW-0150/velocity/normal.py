from pure import *
from extract import D,r6,ids
rad=s.S.Zero
for line in open("normal.dat"):
    coeff,k,*m=map(int,line.split())
    assert k==4-sum(1 if j in (3,6,7) else 2 for j in m) and k>0
    rad+=s.Rational(coeff,12**5*k)*s.prod(w[j] for j in m)
eta=w[3]
N=w[8]-w[4]*w[5]
assert q==0 and s.expand(rad-(-eta**2/9+xi/3))==0
print('integrated derivatives',rad)
assert s.expand(q+gc+rad-64*N/55)==0
act=[h[j] for j in ids]
dg=(D.T*r6).diff(w[8]).applyfunc(s.expand)
assert not set(act).intersection(dg.free_symbols)
F=s.expand(q+gc+rad+dg.dot(s.Matrix(act)))
ell=(-31*h[1]+31*h[2]-32*h[11]+24*h[12])/55
assert s.expand(F-64*N/55-ell-37*eta*T/55)==0
print('normal order four',s.factor(F))
