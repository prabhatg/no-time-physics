"""Signed link response. Bernstein sign-change count with exact-degree interval checks."""
from spectrum import A,C,P,pi,a,q,U,c,D,val,tail,detail
from math import comb
# python-flint calls x.gamma_upper(s) for Gamma(s,x) -- validate below
def ab(u):
    y=A(3)/4
    return (3-4*u)*(u.gamma()-2*y.gamma_upper(u))+8*y**u*(-y).exp()
def K(v):return 2/A(6).sqrt()/(4*a**v)*ab(v)
b0=K(A(1)/2);b1=K(A(5)/8)*(pi/2).sqrt()
outer=b0/18+b1/(A(18)**(A(3)/4))
detail(b0,b1,outer)
assert outer<A('.52')
def bern(i,l,h):
    s=[P[1][k][1]*(-1)**k for k in range(96)]
    if i:s=[j*s[j] for j in range(1,96)]
    n=len(s)-1
    v=[sum(s[k]*comb(k,j)*A(l)**(k-j) for k in range(j,n+1))*(h-l)**j for j in range(n+1)]
    out=[sum(v[k]*comb(j,k)/comb(n,k) for k in range(j+1)) for j in range(n+1)]
    return out
def sign(l,h,i,t):
    arr=bern(i,l,h)
    # derivative tail for [1,14], using the same padded majorant
    m=min(t*w for w in arr)
    print(l,h,i,t,m.str(10))
    assert m>tail
for data in [(0,1,0,-1),(1,2,1,1),(2,13,0,1),(13,14,1,-1),(14,18,0,-1)]:
    sign(*data)
def image(t):
    v=C(0)
    for b,d in reversed(P[1]):
        v=-v*t+b+d*C(t.log(),pi)
    return v-1/t
for l,h,s in [(1,2,1),(13,14,-1)]:
    l=A(l);h=A(h)
    for j in range(90):
        m=(l+h)/2
        y=s*image(m).imag
        if y>tail:h=m
        elif y< -tail:l=m
        else:raise ArithmeticError()
    t=(l+h)/2+A(0,(h-l)/2)
    e=-image(t).real+A(0,tail.upper())
    detail(t,e)
    if s==1:
        assert 1/U>e>q
        print('critical r',(e/q).sqrt().str(13))
    else: assert e<0
lower=D/(1+c*U/(1-U*D))
assert lower>A('.52') and D<1/U
print('general inverse bound',lower.str(12))
