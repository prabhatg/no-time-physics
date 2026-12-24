"""Crossed pairing of two internal strains. All root decisions are rational."""
from fractions import Fraction as F
beta=F(1,4)
V=F(299792458,4000)**2
W=1+beta**2*V/(V-1)
eps=F(1,1000)
r=F(250)
p=F(-997000,2003)
def B(Y):
    return 1/(1+eps*(W-Y-beta**2*V*Y/(V-Y)))
def D(t,a,Y):
    return 1/(1+eps*(t*(1-Y)-a*Y))
def response(swap,Y):
    a,b=(r,p) if swap else (p,r)
    return 1-Y+(1-B(Y))+(1-D(600,a,Y))+(1-D(12000,b,Y))
def delta(Y):
    return (1-Y)*(1-Y/V)/Y
def root(swap):
    l,h=F(0),F(1)
    for _ in range(96):
        m=(l+h)/2
        if response(swap,m)>0:l=m
        else:h=m
    assert response(swap,l)>=0 and response(swap,h)<=0
    assert 0<delta(h)<delta(l)
    if swap:assert delta(h)>eps*beta**2
    else:assert delta(l)<eps*beta**2
    return l,h
for Y in [F(0),F(1),F(1,2)]:
    a,b=[response(swap,Y) for swap in (False,True)]
    if Y in [0,1]:assert a==b
    else:assert a>b
    print('Y %.2f f_direct %.13g f_crossed %.13g gap %.12g'%(Y,a,b,a-b))
A=root(False)
C=root(True)
assert C[1]<A[0]
for tag,(l,h) in [('direct',A),('crossed',C)]:
    print('%s Y %.15g ratio %.13g'%(tag,l,delta(l)/(eps*beta**2)))
