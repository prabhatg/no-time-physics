"""Two-site check and axial period-three ring. Rational outward bounds."""
from fractions import Fraction as F
from math import comb
from leakage import data
a,D,L=data(1)
for u in (F(1,4),F(1)):
    m,h=1-u*D,1+u*D
    es=-u*a-u*u*L[0]/m
    upper=-(u*a+u*u*L[0]/h)/(1+u*u*L[0]/h**2)
    trial=-u*u*L[1]/(1+u*u*data(1,2)[2][1])
    assert min(u*a-u*u*L[0]/m,-u*u*L[2]/m)>trial
    lo=-u*u*L[1]/m-upper
    hi=trial-es
    assert 0<lo<hi and (u<1 or (lo>F('0.00003758') and hi<F('0.00005383')))
    print('2 u',u,'charged gap units 1e-12',int(lo*10**12),int(hi*10**12)+1)

V=3
delta=F(866,1000)
assert delta**2<F(3,4) and F(7,144)<F(1,16)
a=F(1,V**15)
b=sum(F(comb(32,j)*2**(32-j),V**32*max(1,j)) for j in range(33))
D=V*(b+F(32*4,2**31))/delta
def row(r,H):
    return sum(F(comb(32-r,n-r),V**(32-n)*n)*H**n for n in range(max(1,r),33))
def bound(r):
    return sum(V*(row(j,F(1,3))+2*row(j,F(1,4))) for j in (r,32-r))/delta
L=[bound(r) for r in range(33)]
assert L[0]==max(L) and max(L[1:-1])==L[1]
print('3 a D L0 L1 bounds',*(float(y) for y in (a,D,*L[:2])))
for u in (F(1,4),F(1)):
    m=1-u*D
    M=u*a+u*u*L[0]/m
    assert delta*m>u*a
    for r in (1,0):
        w=(2-r)*u*a
        v=u*u*L[r]/(delta*(m-u*a/delta)**2)
        T=5000
        low=w*(1-M*T)-v/T
        hi=(1-r)*u*a+M
        assert 0<low<hi<delta*m
        print('3 u',u,'r',r,'gap units 1e-12',int(low*10**12),int(hi*10**12)+1)
